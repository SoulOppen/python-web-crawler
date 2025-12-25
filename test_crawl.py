import unittest
from crawl import normalize_url,get_first_paragraph_from_html,get_h1_from_html,get_urls_from_html,get_images_from_html,extract_page_data


class TestCrawl(unittest.TestCase):
    def test_normalize_url_https(self):
        input_url = "https://blog.boot.dev/path"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_http(self):
        input_url = "http://blog.boot.dev/path"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_no_protocol(self):
        input_url = "blog.boot.dev/path"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_trailing_slash(self):
        input_url = "https://blog.boot.dev/path/"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_root(self):
        input_url = "https://blog.boot.dev/"
        expected = "blog.boot.dev"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_no_path(self):
        input_url = "https://blog.boot.dev"
        expected = "blog.boot.dev"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_with_query_params(self):
        input_url = "https://blog.boot.dev/path?ref=home"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_with_fragment(self):
        input_url = "https://blog.boot.dev/path#section1"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_query_and_fragment(self):
        input_url = "https://blog.boot.dev/path?ref=home#section1"
        expected = "blog.boot.dev/path"
        self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_double_slash_path(self):
        input_url = "https://blog.boot.dev/path//subpath/"
        expected = "blog.boot.dev/path/subpath"
        self.assertEqual(normalize_url(input_url), expected)
    def test_h1_simple(self):
        html = "<html><body><h1>Hola Mundo</h1></body></html>"
        self.assertEqual(get_h1_from_html(html), "Hola Mundo")

    def test_sin_h1(self):
        html = "<html><body><p>Texto</p></body></html>"
        self.assertEqual(get_h1_from_html(html), "")

    def test_varios_h1(self):
        html = """
        <html>
            <body>
                <h1>Primero</h1>
                <h1>Segundo</h1>
            </body>
        </html>
        """
        self.assertEqual(get_h1_from_html(html), "Primero")

    def test_h1_vacio(self):
        html = "<html><body><h1></h1></body></html>"
        self.assertEqual(get_h1_from_html(html), "")

    def test_h1_con_espacios(self):
        html = "<html><body><h1>   Hola   </h1></body></html>"
        self.assertEqual(get_h1_from_html(html), "Hola")
    def test_parrafo_simple(self):
        html = "<html><body><p>Hola mundo</p></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "Hola mundo")

    def test_sin_parrafo(self):
        html = "<html><body><div>Texto</div></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "")

    def test_varios_parrafos(self):
        html = """
        <html>
            <body>
                <p>Primero</p>
                <p>Segundo</p>
            </body>
        </html>
        """
        self.assertEqual(get_first_paragraph_from_html(html), "Primero")

    def test_parrafo_vacio(self):
        html = "<html><body><p></p></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "")

    def test_parrafo_con_espacios(self):
        html = "<html><body><p>   Hola   </p></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "Hola")
    def test_absolute_url(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<html><body>'
            '<a href="https://blog.boot.dev"><span>Boot.dev</span></a>'
            '</body></html>'
        )

        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]

        self.assertEqual(actual, expected)

    def test_relative_url(self):
        input_url = "https://blog.boot.dev"
        input_body = '<a href="/path">Link</a>'

        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/path"]

        self.assertEqual(actual, expected)

    def test_multiple_links(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<a href="/one">One</a>'
            '<a href="/two">Two</a>'
        )

        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://blog.boot.dev/one",
            "https://blog.boot.dev/two"
        ]

        self.assertEqual(actual, expected)

    def test_ignore_anchor_without_href(self):
        input_url = "https://blog.boot.dev"
        input_body = '<a>Sin href</a>'

        actual = get_urls_from_html(input_body, input_url)
        expected = []

        self.assertEqual(actual, expected)

    def test_nested_anchor(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<a href="/nested"><span><strong>Texto</strong></span></a>'
        )

        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/nested"]

        self.assertEqual(actual, expected)

    def test_duplicate_links(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<a href="/dup">One</a>'
            '<a href="/dup">Two</a>'
        )

        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://blog.boot.dev/dup",
            "https://blog.boot.dev/dup"
        ]

        self.assertEqual(actual, expected)

    def test_fragment_and_mailto(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<a href="#section">Section</a>'
            '<a href="mailto:test@example.com">Mail</a>'
        )

        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://blog.boot.dev#section",
            "mailto:test@example.com"
        ]

        self.assertEqual(actual, expected)
    def test_relative_image(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<html><body>'
            '<img src="/logo.png" alt="Logo">'
            '</body></html>'
        )

        actual = get_images_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/logo.png"]

        self.assertEqual(actual, expected)

    def test_absolute_image(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<img src="https://blog.boot.dev/image.png">'
        )

        actual = get_images_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/image.png"]

        self.assertEqual(actual, expected)

    def test_multiple_images(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<img src="/one.png">'
            '<img src="/two.jpg">'
        )

        actual = get_images_from_html(input_body, input_url)
        expected = [
            "https://blog.boot.dev/one.png",
            "https://blog.boot.dev/two.jpg"
        ]

        self.assertEqual(actual, expected)

    def test_ignore_img_without_src(self):
        input_url = "https://blog.boot.dev"
        input_body = '<img alt="no src">'

        actual = get_images_from_html(input_body, input_url)
        expected = []

        self.assertEqual(actual, expected)

    def test_duplicate_images(self):
        input_url = "https://blog.boot.dev"
        input_body = (
            '<img src="/dup.png">'
            '<img src="/dup.png">'
        )

        actual = get_images_from_html(input_body, input_url)
        expected = [
            "https://blog.boot.dev/dup.png",
            "https://blog.boot.dev/dup.png"
        ]

        self.assertEqual(actual, expected)
    def test_extract_page_data_no_h1(self):
        input_url = "https://example.com"
        input_body = """
        <html><body>
            <p>Only paragraph here.</p>
        </body></html>
        """
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://example.com",
            "h1": '',
            "first_paragraph": "Only paragraph here.",
            "outgoing_links": [],
            "image_urls": []
        }
        self.assertEqual(actual, expected)


    def test_extract_page_data_multiple_links_and_images(self):
        input_url = "https://site.cl"
        input_body = """
        <html><body>
            <h1>Main title</h1>
            <p>Intro paragraph.</p>
            <a href="/a">A</a>
            <a href="https://external.com/b">B</a>
            <img src="/img1.png">
            <img src="https://cdn.site.cl/img2.png">
        </body></html>
        """
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://site.cl",
            "h1": "Main title",
            "first_paragraph": "Intro paragraph.",
            "outgoing_links": [
                "https://site.cl/a",
                "https://external.com/b"
            ],
            "image_urls": [
                "https://site.cl/img1.png",
                "https://cdn.site.cl/img2.png"
            ]
        }
        self.assertEqual(actual, expected)


    def test_extract_page_data_no_paragraphs(self):
        input_url = "https://noparagraph.com"
        input_body = """
        <html><body>
            <h1>No paragraphs</h1>
            <a href="/link">Link</a>
        </body></html>
        """
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://noparagraph.com",
            "h1": "No paragraphs",
            "first_paragraph":'',
            "outgoing_links": ["https://noparagraph.com/link"],
            "image_urls": []
        }
        self.assertEqual(actual, expected)


    def test_extract_page_data_relative_and_absolute_mix(self):
        input_url = "https://mix.com/path"
        input_body = """
        <html><body>
            <h1>Mix</h1>
            <p>Paragraph.</p>
            <a href="relative">Rel</a>
            <a href="/absolute">Abs</a>
        </body></html>
        """
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://mix.com/path",
            "h1": "Mix",
            "first_paragraph": "Paragraph.",
            "outgoing_links": [
                "https://mix.com/relative",
                "https://mix.com/absolute"
            ],
            "image_urls": []
        }
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()