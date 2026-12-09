"""
Visual Studio MCP backend — prompt tools only.
This server does not generate images or receive browser-uploaded photos.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Visual Studio Reference Creator")

COMMON = """
Create a professional vertical 9:16 visual reference sheet.
Use the user's attached reference images in the ChatGPT conversation as the source of truth.
Do not claim this MCP tool has received or analyzed image files.
Use a clean editorial grid, clear hierarchy, readable labels, crisp details,
balanced spacing, safe margins, and a professional presentation.
Do not invent facts or details that are not visible or explicitly supplied.
If a detail is unclear, omit it rather than guessing.
Include a negative prompt to reduce inconsistencies.
"""

MODES = {
    "product": {
        "heading": "PRODUCT VISUAL REFERENCE SHEET",
        "layout": """
Use one large primary product view. Add supporting panels for close-up details,
visible materials and textures, colors, packaging or branding only when visible.
Show alternate angles only if those angles are present in the supplied references.
""",
        "lock": """
Preserve exact silhouette, proportions, colors, pattern, material appearance,
printed text, logo, packaging, attachments, buttons, ports, handles, and all
other visible identifying details. Do not invent specifications, features,
benefits, variants, accessories, or unseen sides.
""",
    },
    "character": {
        "heading": "CHARACTER VISUAL REFERENCE SHEET",
        "layout": """
Use a main full-body view, portrait close-up, and consistent front, side,
and back views only where supported by the references. Expressions may vary
slightly while preserving the same identity.
""",
        "lock": """
Preserve recognizable facial structure, facial proportions, skin appearance,
eyes, hairline, hairstyle, body proportions, and supplied outfit/accessories.
Do not change identity, age, or body type, and do not invent unsupported details.
""",
    },
    "background": {
        "heading": "ENVIRONMENT & BACKGROUND REFERENCE SHEET",
        "layout": """
Use a main wide environment view plus supporting views and close-ups of
important architecture, furniture, surfaces, decor, and lighting where visible.
""",
        "lock": """
Preserve layout, architecture, object placement, furniture, materials, colors,
lighting direction, weather, and atmosphere shown in the references. Do not add,
remove, relocate, or redesign important environmental elements.
""",
    },
}

def build_prompt(mode: str, subject: str = "", details: str = "",
                 visual_style: str = "Clean professional reference board",
                 strict_reference_lock: bool = True) -> dict:
    spec = MODES[mode]
    prompt = f"""
{COMMON}

SUBJECT:
{subject.strip() or "The subject shown in the reference images attached to this ChatGPT conversation."}

SHEET TYPE:
{spec["heading"]}

COMPOSITION:
{spec["layout"]}

ACCURACY REQUIREMENTS:
{spec["lock"]}

USER-PROVIDED DETAILS:
{details.strip() or "Use only details clearly visible in the attached reference images. Do not guess."}

VISUAL STYLE:
{visual_style.strip() or "Clean professional reference board."}

CAMERA AND QUALITY:
High-resolution, crisp focus, realistic textures and proportions, consistent
appearance across all panels, professional visual-reference photography.

{"STRICT REFERENCE LOCK: The supplied images override generic styling instructions. Do not redesign or embellish the subject." if strict_reference_lock else "REFERENCE GUIDANCE: Stay faithful to the supplied images and avoid unsupported details."}

NEGATIVE PROMPT:
Wrong shape, altered proportions, inaccurate colors, invented branding, misspelled
labels, extra accessories, missing parts, inconsistent details between panels,
duplicate objects, distorted geometry, blurry details, clutter, watermark,
unrelated objects, unsupported claims.

IMPORTANT:
Attach the original reference images to the ChatGPT conversation when using this
prompt. This tool returns prompt text only; it does not receive or transmit images.
""".strip()
    return {
        "mode": mode,
        "subject": subject.strip(),
        "prompt": prompt,
        "image_generation_note": "Attach the original reference images in ChatGPT; this tool only prepares prompt text.",
    }

@mcp.tool()
def create_product_sheet_prompt(subject: str = "", details: str = "",
                                visual_style: str = "Professional studio reference board, clean neutral background, clear labels",
                                strict_reference_lock: bool = True) -> dict:
    """Create a detailed 9:16 product reference-sheet prompt. Attach product photos separately in ChatGPT."""
    return build_prompt("product", subject, details, visual_style, strict_reference_lock)

@mcp.tool()
def create_character_sheet_prompt(subject: str = "", details: str = "",
                                  visual_style: str = "Professional character design reference board, clean neutral background",
                                  strict_reference_lock: bool = True) -> dict:
    """Create a detailed 9:16 character reference-sheet prompt. Attach character photos separately in ChatGPT."""
    return build_prompt("character", subject, details, visual_style, strict_reference_lock)

@mcp.tool()
def create_background_sheet_prompt(subject: str = "", details: str = "",
                                   visual_style: str = "Professional cinematic environment reference board",
                                   strict_reference_lock: bool = True) -> dict:
    """Create a detailed 9:16 environment/background reference-sheet prompt. Attach environment photos separately in ChatGPT."""
    return build_prompt("background", subject, details, visual_style, strict_reference_lock)

if __name__ == "__main__":
    # Local development only. Do not expose an unauthenticated server publicly.
    mcp.run(transport="streamable-http")
