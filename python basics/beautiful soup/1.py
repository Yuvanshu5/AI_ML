# from bs4 import BeautifulSoup

# html = """
# <html>
#   <head>
#     <title>My First Page</title>
#   </head>
#   <body>
#     <h1>Hello Manas</h1>
#     <p>This is paragraph one</p>
#     <p>This is paragraph two</p>
#   </body>
# </html>
# """

# soup = BeautifulSoup(html, "html.parser")

# print(soup)
# print(soup.title)
# print(soup.title.string)






from bs4 import BeautifulSoup

html = """
<html>
  <body>
    <h1 class="title">Main Heading</h1>
    <p class="content">First paragraph</p>
    <p class="content">Second paragraph</p>
    <p id="footer">Footer text</p>
  </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

# 1️⃣ Print heading text
heading = soup.find("h1", class_="title")
print("Heading:", heading.text)

# 2️⃣ Print all paragraphs with class "content"
paragraphs = soup.find_all("p", class_="content")
print("Content paragraphs:")
for p in paragraphs:
    print(p.text)

# 3️⃣ Print footer text
footer = soup.find("p", id="footer")
print("Footer:", footer.text)
