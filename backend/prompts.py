DEFAULT_STUDIO_PROMPT = """Create a professional e-commerce catalog photograph of this furniture piece in a strict 1:1 square aspect ratio.
- Framing: Cleanly centered with balanced negative space so the product feels neither cropped nor floating, ready for website grids, marketplaces, print, and social media.
- Product Integrity: Keep the original furniture piece 100% untouched—no change in dimensions, proportions, scale, colour, polish, material, cane/rattan pattern, or wood grain.
- Photoshoot Look: Realistic studio lighting with natural floor shadows and proper grounding; zero AI artifacts or distortions.
- Background: Minimal, premium catalog-ready setting with a neutral or warm textured wall and clean wooden or neutral flooring.
- Consistency: Maintain a cohesive visual language across the entire furniture collection."""

FRONT_ANGLE_SUFFIX = (
    "\n\nCamera angle: Straight-on FRONT perspective, eye-level, "
    "cleanly centered in a 1:1 square frame."
)

SIDE_ANGLE_SUFFIX = (
    "\n\nCamera angle: Clean 45-degree or 90-degree SIDE profile perspective "
    "showing depth, side profile, and joinery, cleanly centered in a 1:1 square frame."
)


def build_grouping_prompt(num_images: int) -> str:
    return (
        f"You are organizing {num_images} raw workshop furniture photos (indexed 0 to {num_images - 1}). "
        "Each photo is labeled with its 0-based index immediately before the image.\n\n"
        "Step 1 (`image_tags`): For EVERY image 0 to "
        f"{num_images - 1}, identify its exact `furniture_type` (e.g., Cane-panel Bed, Spindle-footboard Bed, "
        "Striped Armchair, Floral-back Armchair, Bobbin-leg Console Table, White Fluted Nightstand, Cane-drawer Nightstand) "
        "and its `distinctive_traits` (wood color, upholstery fabric, footboard/headboard design, leg style, drawer count).\n\n"
        "Step 2 (`groups`): Cluster the images so that each group contains ALL photos of the EXACT SAME physical furniture piece "
        "(front, side, back, or slightly different angles/duplicate shots of the same piece).\n"
        "CRITICAL RULES:\n"
        "- NEVER mix different furniture types in the same group (e.g., never group a bed with a chair, or a table with a nightstand).\n"
        "- NEVER mix two different designs of the same type (e.g., a bed with a solid cane footboard is DIFFERENT from a bed with vertical wooden spindles on the footboard; a white fluted nightstand is DIFFERENT from a cane-drawer nightstand).\n"
        "- DO group all photos of the same exact piece together even if there are 4, 5, or more shots of it—do NOT split the same piece into duplicate groups.\n"
        f"- Every index from 0 to {num_images - 1} must appear in exactly one group, with no duplicates and no omissions."
    )


def build_metadata_prompt(forbidden_first_words: list[str]) -> str:
    forbidden_str = ", ".join(sorted(set(forbidden_first_words))) if forbidden_first_words else "None"
    return f"""Analyze this studio photograph of a handcrafted furniture piece and generate catalog metadata.

NAMING RULES:
- Provide TWO distinct name options (`name_option_1` and `name_option_2`).
- Each name MUST follow the pattern: `<Evocative 1-word artisan name> <Material/Piece Type>` (e.g., "Ruma Rattan Sofa", "Nora Chair", "Kaya Side Table").
- Use short, evocative, memorable 1-word artisan names with an Indian or minimalist global feel (e.g., Aarav, Tara, Sona, Kavya, Mira, Zora, Luma, Ira, Devan, Kora, Vela, Oria, Prana, Tala, Maya, Bodhi, Alva,Surya, Nila, Riya).
- CRITICAL DEDUPLICATION RULE: Do NOT use any of these already-used first words for either `name_option_1` or `name_option_2`:
  [{forbidden_str}]
- `name_option_1` and `name_option_2` must also have DIFFERENT first words from each other.

DESCRIPTION (`short_description`) STYLE RULES:
- Write 2 to 3 warm, refined, inviting sentences.
- MUST start with `"The {{name_option_1}}..."` (using the exact `name_option_1` you chose).
- Highlight specific visual design details visible in the photo (wood grain, bobbin-turned legs, fluted/carved details, cane weave, scalloped apron, cabriole legs, upholstery pattern, finish, hardware) and how it fits naturally into a home.
- Match this exact tone, warmth, and rhythm:
  * "The Kashi Bed brings timeless French-inspired grace to the bedroom, pairing a hand-carved solid teakwood frame with airy woven cane panels on both the headboard and footboard. Its gently arched silhouette, floral crest detailing, and cabriole legs lend a refined, heirloom quality that feels effortlessly inviting and serene."
  * "The Rumi Bedside Table celebrates traditional woodturning with its distinctive bobbin-turned corner posts and tapered feet. Crafted in warm teakwood with two smooth-gliding drawers and antique brass knobs, it brings rich texture, artisanal character, and practical bedside storage to any bedroom."

SPECIFICATION FIELDS:
- `category`: Clean catalog category (e.g., "Consoles & Sideboards", "Dining Chairs", "Sofas", "Accent Chairs", "Bedside & End Tables", "Beds", "Coffee Tables", "Ottomans & Benches", "Dining Tables").
- `material`: Accurate materials visible ending with a period (e.g., "Teak Wood & Woven Natural Rattan (Cane).", "Teak Wood, Natural Cane & Printed Cotton Upholstery.", "Teak Wood.").
- `finish`: Surface finish visible (e.g., "Melamine Matt", "Duco Matt", "Melamine & Duco Matt", "Satin Lacquer Matt", or "Melamine Matt Base").
- `polish_color`: Polish/colour tone with customisation note (e.g., "Medium Walnut (Polish can be customised)", "Soft Ivory White (Colour & Polish can be customised)", or "Medium Walnut Base (Upholstery can be customised)").
- `fabric_required`: "Not Applicable" if there is no upholstery; otherwise estimate realistic metres (e.g., "1.5 metres" for dining chair, "2 metres" or "2.5 metres" for armchair, "3 metres" for ottoman, "9 metres" for 3-seater sofa).
- `dimensions`: Realistic estimated dimensions in inches formatted as `Height: XX" | Width: YY" | Depth: ZZ"` (for beds, append ` (Queen/King Customisable)`).
"""
