import os
import re

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.graph import END, START, StateGraph

from agents import (
    artist_prompt,
    cloud_artist,
    cloud_coder,
    designer_prompt,
    local_reviewer,
    reviewer_prompt,
)
from image_gen import generate_image, load_pipeline
from state import AgentState
from tools import OUTPUT_DIR, lint_html_code, write_web_files

load_dotenv()

MAX_DESIGNER_ATTEMPTS = 3
IMAGE_COUNT_PATTERN = re.compile(r"(\d+)\s*(?:images?|photos?|pics?)", re.IGNORECASE)


def count_requested_images(user_request: str) -> int:
    match = IMAGE_COUNT_PATTERN.search(user_request)
    return int(match.group(1)) if match else 1


def image_filename(index: int) -> str:
    # One place for the name, so designer and artist always agree
    return f"hero_image_{index}.jpg"


def extract_text(content) -> str:
    """Flatten a chat message's .content into plain text."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts)
    return ""


def run_designer(state: AgentState) -> dict:
    prior_errors = state.get("linter_errors") or []
    num_images = count_requested_images(state["user_request"])
    names = ", ".join(image_filename(i) for i in range(1, num_images + 1))

    prompt_text = f"Build a complete website for this request:\n{state['user_request']}"
    prompt_text += (
        f"\nPlace these images in the product cards with <img> tags: {names}. "
        "Size them with CSS."
    )
    if prior_errors:
        prompt_text += (
            "\n\nYour previous attempt failed the linter with these errors. "
            "Fix every one of them and try again:\n" + "\n".join(prior_errors)
        )

    response = cloud_coder.invoke([designer_prompt, HumanMessage(content=prompt_text)])
    text = extract_text(response.content)
    match = re.search(r"<!DOCTYPE\s+html.*?</html>", text, re.IGNORECASE | re.DOTALL)

    if not match:
        error_msg = "LINTER FAILED: No complete <!DOCTYPE html>...</html> document in the response."
        print(error_msg)
        print("Response started with:", text[:300])
        print("Response ended with:", text[-300:])
        return {"linter_errors": [error_msg], "iteration_count": 1}

    html_content = match.group(0)
    lint_result = lint_html_code.invoke(html_content)
    print(lint_result)

    if lint_result.startswith("LINTER FAILED"):
        return {"html_code": html_content, "linter_errors": [lint_result], "iteration_count": 1}

    print(write_web_files.invoke({"html_content": html_content, "filename": "index.html"}))
    return {"html_code": html_content, "linter_errors": [], "iteration_count": 1}


def run_reviewer(state: AgentState) -> dict:
    try:
        response = local_reviewer.invoke([reviewer_prompt, HumanMessage(content=state["html_code"])])
        review_notes = extract_text(response.content)
    except Exception as e:
        print(f"Could not reach the local reviewer model: {e}")
        print("Is Ollama running? Try `ollama serve`.")
        review_notes = "Review unavailable: could not connect to the local Ollama reviewer model."

    return {"review_notes": review_notes}


def run_human_gatekeeper(state: AgentState) -> dict:
    num_images = count_requested_images(state["user_request"])

    print(
        f"\nThe artist step will generate {num_images} image(s) "
        "on this computer (free)."
    )
    approved = input("Proceed with image generation? (y/n): ").strip().lower() == "y"

    if not approved:
        print("Image generation declined. Skipping the artist step.")

    return {"gatekeeper_approved": approved}


def run_artist(state: AgentState) -> dict:
    num_images = count_requested_images(state["user_request"])

    prompt_request = (
        f"The website request was: {state['user_request']}\n"
        f"Here is the website HTML:\n{state['html_code']}\n\n"
        f"Provide exactly {num_images} image prompt(s), matching the products in the order "
        "they appear, one per line, under 50 words each, with no numbering and no extra commentary."
    )
    response = cloud_artist.invoke([artist_prompt, HumanMessage(content=prompt_request)])
    lines = extract_text(response.content).splitlines()
    prompts = [line.strip() for line in lines if line.strip()][:num_images]

    try:
        pipe = load_pipeline()
    except Exception as e:
        print(f"Could not load the image model: {e}")
        return {"asset_prompts": prompts}

    for i, prompt in enumerate(prompts, start=1):
        filename = image_filename(i)
        try:
            generate_image(pipe, prompt, os.path.join(OUTPUT_DIR, filename))
            print(f"Saved {filename}")
        except Exception as e:
            print(f"Image {i} failed: {e}")

    return {"asset_prompts": prompts}


def route_after_designer(state: AgentState) -> str:
    if state["linter_errors"]:
        if state["iteration_count"] >= MAX_DESIGNER_ATTEMPTS:
            print(f"Designer failed to pass the linter after {MAX_DESIGNER_ATTEMPTS} attempts. Stopping.")
            return "end"
        return "designer"
    return "reviewer"


def route_after_gatekeeper(state: AgentState) -> str:
    return "artist" if state.get("gatekeeper_approved") else "end"


graph = StateGraph(AgentState)
graph.add_node("designer", run_designer)
graph.add_node("reviewer", run_reviewer)
graph.add_node("gatekeeper", run_human_gatekeeper)
graph.add_node("artist", run_artist)

graph.add_edge(START, "designer")
graph.add_conditional_edges(
    "designer",
    route_after_designer,
    {"designer": "designer", "reviewer": "reviewer", "end": END},
)
graph.add_edge("reviewer", "gatekeeper")
graph.add_conditional_edges(
    "gatekeeper",
    route_after_gatekeeper,
    {"artist": "artist", "end": END},
)
graph.add_edge("artist", END)

app = graph.compile()


if __name__ == "__main__":
    user_request = input("What kind of website would you like to build? ")

    result = app.invoke(
        {
            "user_request": user_request,
            "html_code": "",
            "linter_errors": [],
            "review_notes": "",
            "asset_prompts": [],
            "iteration_count": 0,
            "gatekeeper_approved": False,
        }
    )

    if result.get("html_code") and not result.get("linter_errors"):
        print("\nWebsite generated successfully!")
        print("\nReviewer notes:")
        print(result.get("review_notes", ""))

        prompts = result.get("asset_prompts") or []
        if prompts:
            print("\nGenerated image prompts:")
            for i, prompt in enumerate(prompts, start=1):
                print(f"{i}. {prompt}")

        print(f"\nSee the {OUTPUT_DIR} folder for the generated site.")
    else:
        print(
            f"\nThe designer could not produce HTML that passed the linter after "
            f"{MAX_DESIGNER_ATTEMPTS} attempts. Nothing was saved."
        )