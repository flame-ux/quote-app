from flask import Flask, request, send_file
from PIL import Image, ImageDraw, ImageFont
import io, textwrap

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate():
    quote = request.form.get("quote", "Hello World")
    img = Image.new("RGB", (600, 400), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    font = ImageFont.load_default()
    wrapped = textwrap.fill(quote, width=30)
    draw.text((50, 150), wrapped, font=font, fill=(0,0,0))

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return send_file(buf, mimetype="image/png", download_name="quote.png")

if __name__ == "__main__":
    app.run(debug=True)