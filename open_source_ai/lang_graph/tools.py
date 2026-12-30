import os
import re

from langchain_core.tools import tool

OUTPUT_DIR = "./site_output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


@tool
def write_web_files(html_content: str, filename: str = "index.html") -> str:
    """Write html_content to a file inside the sandboxed output directory."""
    try:
        safe_filename = os.path.basename(filename)
        output_path = os.path.join(OUTPUT_DIR, safe_filename)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return f"Successfully wrote file to {output_path}"
    except Exception as e:
        return f"Error writing file: {e}"


@tool
def lint_html_code(html_content: str) -> str:
    """Lint html_content for required tags and absence of markdown code fences."""
    problems = []

    if not re.search(r"<!DOCTYPE\s+html", html_content, re.IGNORECASE):
        problems.append("Missing <!DOCTYPE html> declaration.")

    if not re.search(r"<html[\s>]", html_content, re.IGNORECASE):
        problems.append("Missing <html> tag.")

    if not re.search(r"<style[\s>]", html_content, re.IGNORECASE):
        problems.append("Missing <style> tag.")

    if "```" in html_content:
        problems.append("Contains markdown code fences (```).")

    if problems:
        return "LINTER FAILED: " + " ".join(problems)

    return "LINTER PASSED"