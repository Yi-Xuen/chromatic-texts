"""Pack index.html and its fonts into one file that opens without a server."""
import base64, pathlib, re
root = pathlib.Path(__file__).parent
page = (root / "index.html").read_text()
page = re.sub(r"url\((fonts/[^)]+)\)", lambda m: "url(data:font/woff2;base64," + base64.b64encode((root / m[1]).read_bytes()).decode() + ")", page)
(root / "chromatic-alphabet.html").write_text(page)
