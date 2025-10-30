try:
	import fitz
except Exception:
	fitz = None

if fitz is not None and not hasattr(fitz.Rect, "get_area"):
	def get_area(self):
		# width and height are properties on fitz.Rect; compute area as product
		try:
			return self.width * self.height
		except Exception:
			# Fall back to manual calculation from coordinates
			return abs((self.x1 - self.x0) * (self.y1 - self.y0))

	fitz.Rect.get_area = get_area

from pdf2docx import Converter

old_doc = "Time Table.pdf"          # remove extra space before .pdf
new_doc = "BS_CS_Time_Table.docx"   # use safe filename (no parentheses)

obj = Converter(old_doc)
obj.convert(new_doc)
obj.close()
