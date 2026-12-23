from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


def _draw_cover(c: canvas.Canvas, width: float, height: float, title: str, subtitle: str) -> None:
    c.setStrokeColorRGB(0.2, 0.2, 0.2)
    c.setLineWidth(1.5)
    c.rect(15 * mm, 15 * mm, width - 30 * mm, height - 30 * mm)

    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(width / 2, height - 110 * mm, title)

    c.setFont("Helvetica", 13)
    c.drawCentredString(width / 2, height - 125 * mm, subtitle)
    c.showPage()


def build_product_pdf(product, output_path: str, paper: str = "A4") -> None:
    page_size = A4 if paper.upper() == "A4" else LETTER
    c = canvas.Canvas(output_path, pagesize=page_size)
    width, height = page_size

    _draw_cover(c, width, height, product.title, product.subtitle)

    for page in product.pages:
        y = height - 25 * mm
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(20 * mm, y, page.title)

        y -= 8 * mm
        c.setFont("Helvetica", 10)
        c.setFillColorRGB(0.35, 0.35, 0.35)
        c.drawString(20 * mm, y, page.instructions)
        c.setFillColorRGB(0, 0, 0)
        y -= 16 * mm

        if page.layout == "tracing":
            for item in page.items:
                if y < 30 * mm:
                    break
                c.setFont("Helvetica-Bold", 14)
                c.drawString(20 * mm, y, item.label)

                trace_unit = item.subtext or item.label
                c.setFillColorRGB(0.75, 0.75, 0.75)
                c.setFont("Helvetica", 22)
                c.drawString(72 * mm, y, f"{trace_unit}   {trace_unit}   {trace_unit}")
                c.setFillColorRGB(0, 0, 0)

                c.line(70 * mm, y - 3 * mm, width - 20 * mm, y - 3 * mm)
                c.setDash(2, 2)
                c.line(70 * mm, y + 4 * mm, width - 20 * mm, y + 4 * mm)
                c.setDash()
                y -= 26 * mm

        elif page.layout == "planner":
            for item in page.items:
                if y < 30 * mm:
                    break
                c.rect(20 * mm, y - 1 * mm, 4.5 * mm, 4.5 * mm)
                c.setFont("Helvetica-Bold", 11)
                c.drawString(28 * mm, y, item.label)

                c.setStrokeColorRGB(0.7, 0.7, 0.7)
                c.line(28 * mm, y - 6 * mm, width - 20 * mm, y - 6 * mm)
                c.setStrokeColorRGB(0, 0, 0)
                y -= 16 * mm

        elif page.layout == "photo_album":
            box_w = width - 40 * mm
            box_h = 85 * mm
            for item in page.items[:2]:
                if y - box_h < 25 * mm:
                    break
                c.setDash(4, 4)
                c.setStrokeColorRGB(0.55, 0.55, 0.55)
                c.rect(20 * mm, y - box_h, box_w, box_h)
                c.setDash()

                c.setStrokeColorRGB(0, 0, 0)
                c.setFont("Helvetica-Oblique", 10)
                c.setFillColorRGB(0.6, 0.6, 0.6)
                c.drawCentredString(width / 2, y - box_h / 2, "Place Photo / Printed Memory Here")

                c.setFillColorRGB(0, 0, 0)
                c.setFont("Helvetica-Bold", 11)
                c.drawString(20 * mm, y - box_h - 6 * mm, item.label)

                if item.subtext:
                    c.setFont("Helvetica", 9)
                    c.setFillColorRGB(0.35, 0.35, 0.35)
                    c.drawString(20 * mm, y - box_h - 11 * mm, item.subtext)
                    c.setFillColorRGB(0, 0, 0)

                y -= box_h + 24 * mm

        else:  # "journal"
            for item in page.items[:3]:
                if y < 55 * mm:
                    break
                c.setFont("Helvetica-Bold", 12)
                c.drawString(20 * mm, y, item.label)
                y -= 7 * mm

                c.setStrokeColorRGB(0.75, 0.75, 0.75)
                for _ in range(4):
                    c.line(20 * mm, y, width - 20 * mm, y)
                    y -= 8 * mm
                c.setStrokeColorRGB(0, 0, 0)
                y -= 8 * mm

        c.showPage()

    c.save()
