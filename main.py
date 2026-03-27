import pdfplumber



file = "Txtbook.pdf"
keyword = "1."

"""

- While Loop
    - Which page:
        - Which Questions (1,4,7,9...)
"""

with pdfplumber.open(file) as pdf:
    page = pdf.pages[51]
    words = page.extract_words()

    for i in words:
        if i['text'] == keyword:
            print(f"Found '{keyword}' at: ",i)

            im = page.to_image(resolution=150)

            bbox = (i['x0'], i['top'], i['x1'], i['bottom'])

            cropped = im.crop(bbox)

            cropped.show()

            break
        else:

            print("NoValue")






