from fpdf import FPDF

# Create a FPDF object 
# Layout ('P','L')
# Unit ('mm','cm','in')
# Format ('A2','A4',(default),'A5','Letter','Legal',(100,150))
pdf = FPDF('P', 'mm', 'Letter')

# Add page
pdf.add_page()

# Specify font
# Fonts ('times','courier','helvetica','symbol','zpfdingbats')
# 'B' (bold), 'U' (underline), 'I', (italics), '' (regular), combination (i.e., ('BU'))
pdf.set_font('helvetica', '', 16)

# Add text
# w = width
# h = height
# txt = your text
# ln (0 False; 1 True - move cursor down to the next line)

pdf.cell(120, 10, 'Hello World!', )
pdf.cell(80, 10, 'Good Bye World!')

pdf.output('pdf1_test.pdf')