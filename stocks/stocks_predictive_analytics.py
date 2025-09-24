# pip install python-pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

from contents_en import main_slides_en, reserve_slides_en
from contents_de import main_slides_de, reserve_slides_de 


# ---------- Helpers ----------
def add_title_slide(prs, title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[0])  # Title Slide
    slide.shapes.title.text = title
    if subtitle:
        slide.placeholders[1].text = subtitle
    return slide

def add_bulleted_slide(prs, title, bullets=None, notes=None):
    """
    bullets: list where each item is either a string or a dict:
        - "Text" (level=0)
        - {"text": "Text", "level": 0}
    """
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content
    slide.shapes.title.text = title

    if bullets:
        tx_box = slide.shapes.placeholders[1].text_frame
        tx_box.clear()
        for i, item in enumerate(bullets):
            if isinstance(item, str):
                text, level = item, 0
            else:
                text = item.get("text", "")
                level = int(item.get("level", 0))

            if i == 0:
                p = tx_box.paragraphs[0]
            else:
                p = tx_box.add_paragraph()
            p.text = text
            p.level = max(0, min(level, 4))  # clamp indentation levels
            p.font.size = Pt(20)

    if notes:
        slide.notes_slide.notes_text_frame.text = notes
    return slide

def add_section_header(prs, title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[2])  # Section Header
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle
    return slide

def save(prs, fname):
    prs.save(fname)
    print(f"Saved: {fname}")

def build_presentation(lang):
    output_file = f"Predictive_Analytics_Platform_Architecture_{lang}.pptx"
    if lang == "en":
        main_slides = main_slides_en
        reserve_slides = reserve_slides_en
    elif lang == "de":
        main_slides = main_slides_de
        reserve_slides = reserve_slides_de
    else:
        raise ValueError(f"Unsupported language: {lang}")
    
    # ---------- Build the deck ----------
    prs = Presentation()

    # Optional: set a clean, readable default font for the theme (best effort)
    # for slide_master in prs.slide_masters:
    #     for style in slide_master.text_styles:
    #         for level in style.levels:
    #             if level is not None and level.font is not None:
    #                 try:
    #                     level.font.name = "Calibri"
    #                 except Exception:
    #                     pass

    # Create main slides
    for spec in main_slides:
        t = spec["type"]
        if t == "title":
            s = add_title_slide(prs, spec["title"], spec.get("subtitle"))
            if spec.get("notes"):
                s.notes_slide.notes_text_frame.text = spec["notes"]
        elif t == "bulleted":
            add_bulleted_slide(prs, spec["title"], spec.get("bullets", []), spec.get("notes"))
        elif t == "section":
            add_section_header(prs, spec["title"], spec.get("subtitle", ""))
            # notes on section headers are optional

    # Add reserve slides
    for spec in reserve_slides:
        t = spec["type"]
        if t == "section":
            add_section_header(prs, spec["title"], spec.get("subtitle", ""))
        elif t == "bulleted":
            add_bulleted_slide(prs, spec["title"], spec.get("bullets", []), spec.get("notes"))
    
    save(prs, output_file)


if __name__ == "__main__":
    # build_presentation("en")
    build_presentation("de")
