"""Static brand directory for the foundation-stage website.

This is presentation copy, not a product data model. When sub-brands get real
features, their data should move into the owning service or app.
"""

BRANDS = (
    {
        "number": "01",
        "slug": "manufacturers",
        "name": "Manufacturers",
        "monogram": "MF",
        "discipline": "Industry & engineering",
        "tagline": "Inside the companies that build the machines.",
        "summary": (
            "The companies, engineers, and factory-floor stories behind the "
            "machines we love."
        ),
        "description": (
            "A home for the makers, engineers, designers, and factory-floor "
            "storytellers behind the computers and cars we love. Manufacturers "
            "turns company names back into human work."
        ),
        "focus": (
            "Company profiles and the people behind the badges",
            "Model histories, specifications, and how things get made",
            "Stories from the factory floor and the engineering desk",
        ),
        "url_name": "brand-manufacturers",
    },
    {
        "number": "02",
        "slug": "indesome",
        "name": "IndeSome",
        "monogram": "IS",
        "discipline": "Industrial design",
        "tagline": "Industrial design, from first sketch to final form.",
        "summary": (
            "Independent industrial design, shown from first sketch to "
            "finished object."
        ),
        "description": (
            "Where independent industrial designers show how things take shape: "
            "the research, the wrong turns, the surfaces, and the small details "
            "that make an object feel inevitable."
        ),
        "focus": (
            "Industrial design portfolios and process work",
            "Sketch-to-product case studies",
            "Thoughtful critique and collaboration",
        ),
        "url_name": "brand-indesome",
    },
    {
        "number": "03",
        "slug": "autolovers",
        "name": "AutoLovers",
        "monogram": "AL",
        "discipline": "Car culture",
        "tagline": "For people who feel the road.",
        "summary": (
            "Drivers, builders, collectors, and the roads that connect them."
        ),
        "description": (
            "The car culture wing of TechLovers: drivers, builders, collectors, "
            "and trackside regulars sharing the machines they live with and the "
            "roads that shape them."
        ),
        "focus": (
            "Ownership stories, build logs, and road notes",
            "Technical talk without the gatekeeping",
            "Meetups, drives, and local community links",
        ),
        "url_name": "brand-autolovers",
    },
    {
        "number": "04",
        "slug": "carender",
        "name": "Carender",
        "monogram": "CR",
        "discipline": "Car design & portfolio",
        "tagline": "Car design, portfolios, and a future marketplace.",
        "summary": (
            "Car design portfolios and community, with a working app already in "
            "its own repository."
        ),
        "description": (
            "Carender is the car-design social and portfolio space in the "
            "TechLovers family. It already has a working Django codebase in its "
            "own repository; this site only reserves its place here for now."
        ),
        "focus": (
            "Car design portfolios and concept work",
            "Designer profiles and constructive feedback",
            "A future path to a curated marketplace",
        ),
        "url_name": "brand-carender",
    },
)

BRANDS_BY_SLUG = {brand["slug"]: brand for brand in BRANDS}
