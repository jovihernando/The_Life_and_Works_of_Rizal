from flask import Flask, render_template

app = Flask(__name__)

NETWORK_LOCATIONS = [
    {
        "stage": "1. Writing & Research Locations",
        "places": "Madrid, Paris, Wilhelmsfeld, Heidelberg, Brussels, Biarritz & Ghent",
        "novel": "Noli Me Tángere & El Filibusterismo",
        "details": (
            "José Rizal's writing and research took place across European cities including "
            "Madrid, Paris, Wilhelmsfeld, Heidelberg, and Brussels, allowing him to continue "
            "his studies, connect with fellow Filipino reformists, and examine colonial "
            "injustices. Lodging in Wilhelmsfeld, he made key corrections to Noli Me "
            "Tángere before final revisions and proofing in Berlin during the winter of 1886. "
            "For El Filibusterismo, accounts place its completion in Biarritz (March 29, 1891) "
            "and in Brussels (April 1891)."
        ),
    },
    {
        "stage": "2. Printing & Financial Rescue Networks",
        "places": "Berlin (Berliner Buchdruckerei-Actien-Gesellschaft) & Ghent (F. Meyer-Van Loo Press)",
        "novel": "Noli Me Tángere (1887) & El Filibusterismo (1891)",
        "details": (
            "Publication relied on vital support from fellow Filipinos. Noli Me Tángere was "
            "printed in Berlin in 1887 via Berliner Buchdruckerei-Actien-Gesellschaft with "
            "financial assistance from Máximo Viola. El Filibusterismo was printed in Ghent in "
            "1891 via F. Meyer-Van Loo Press with financial backing from Valentin Ventura."
        ),
    },
    {
        "stage": "3. Smuggling & Distribution Routes",
        "places": "Berlin, Ghent → Hong Kong & Singapore → Manila Harbor & Bookshops",
        "novel": "Noli Me Tángere & El Filibusterismo",
        "details": (
            "Copies moved through maritime trade hubs in Hong Kong and Singapore toward "
            "Manila. For Noli Me Tángere, José Maria Basa in Hong Kong handed a courier three "
            "sacks of 50 copies each to sneak into Manila harbor, while historical accounts "
            "also note sales in a Manila bookshop using a changed cover to avoid notice. For "
            "El Filibusterismo, Rizal sent two copies to Hong Kong right after printing, while "
            "boxed first-edition shipments to Hong Kong faced near-total confiscation."
        ),
    },
    {
        "stage": "4. Historical Significance & Title Origins",
        "places": "Transnational Reform Network & The Philippines",
        "novel": "Noli Me Tángere & El Filibusterismo",
        "details": (
            "Noli Me Tángere draws from John 20:17 ('Touch me not' / 'Stop holding on to Me') "
            "and also evoked painful facial/eyelid lesions irritated by touch in Rizal's era. "
            "El Filibusterismo (The Subversive / The Reign of Greed) confronted deeper systemic "
            "corruption. Together, both novels awakened Filipino nationalism and exposed "
            "injustices under Spanish colonial rule."
        ),
    },
]

CENSORSHIP_CASES = [
    {
        "id": "font_commission",
        "title": "1856 Censorship Commission & Fr. Salvador Font's Report",
        "authority": "Comisión Permanente de Censura (Est. 1856)",
        "summary": (
            "Established in 1856, the Comisión Permanente de Censura reviewed Noli Me "
            "Tángere after Governor-General Terrero referred it. Tondo parish priest Fr. "
            "Salvador Font authored the final report, and the censorship commission "
            "recommended a ban prohibiting importation, reproduction, and circulation—though "
            "sources differ on whether a formal ban was swiftly enforced or not formally "
            "enacted despite the recommendation."
        ),
        "counter_strategy": (
            "Despite official scrutiny and conflicting accounts of formal enforcement, "
            "reformists and readers circulated copies discreetly while debating the novels' "
            "portrayal of colonial society."
        ),
    },
    {
        "id": "hong_kong_manila_smuggling",
        "title": "Hong Kong Courier Sacks & Disguised Manila Bookshop Sales",
        "authority": "Maritime & Local Distribution Channels",
        "summary": (
            "Colonial authorities sought to restrict writings critical of the government and "
            "social abuses, making direct or overt entry into Manila hazardous."
        ),
        "counter_strategy": (
            "José Maria Basa in Hong Kong passed a courier three sacks of 50 copies of Noli "
            "Me Tángere for entry into Manila harbor, and accounts note copies sold in a "
            "Manila bookshop with a changed cover to avoid notice."
        ),
    },
    {
        "id": "ghent_to_hong_kong_cargo",
        "title": "Ghent Press to Hong Kong Shipments (El Filibusterismo)",
        "authority": "Overseas Cargo & Customs Interception",
        "summary": (
            "After printing El Filibusterismo in Ghent in 1891 with Valentin Ventura's help, "
            "Rizal sent two copies to Hong Kong right after printing, while boxed first-edition "
            "shipments to Hong Kong saw almost all boxes confiscated."
        ),
        "counter_strategy": (
            "Rizal and his network combined personal dispatches with overseas shipping routes "
            "so the novel's ideas could still reach reformists and readers."
        ),
    },
]

ARCHIVE_SOURCES = [
    {
        "category": "Title & Literary Origins",
        "title": "Noli Me Tángere (John 20:17 & Medical Meaning) and El Filibusterismo",
        "period": "1886–1891",
        "summary": (
            "Noli Me Tángere echoes John 20:17 and also referred in Rizal's time to painful "
            "facial/eyelid lesions irritated by touch. El Filibusterismo ('The Subversive' / "
            "'The Reign of Greed') carried Rizal's sharper political critique."
        ),
    },
    {
        "category": "Writing, Proofing & Completion",
        "title": "Wilhelmsfeld, Berlin Proofing (Winter 1886) & Biarritz / Brussels Completion",
        "period": "1886–1891",
        "summary": (
            "Rizal worked across Madrid, Paris, Wilhelmsfeld, Heidelberg, and Brussels, "
            "correcting Noli Me Tángere in Wilhelmsfeld before final revisions and proofing "
            "in Berlin in winter 1886, while El Filibusterismo's completion is placed in "
            "Biarritz (March 29, 1891) by one source and Brussels (April 1891) by another."
        ),
    },
    {
        "category": "Financial Rescue & Presses",
        "title": "Berlin (Máximo Viola, 1887) & Ghent (Valentin Ventura, 1891)",
        "period": "1887 & 1891",
        "summary": (
            "Máximo Viola funded Noli Me Tángere at Berliner Buchdruckerei-Actien-Gesellschaft "
            "in Berlin (1887), while Valentin Ventura helped finance El Filibusterismo at "
            "F. Meyer-Van Loo Press in Ghent (1891)."
        ),
    },
    {
        "category": "Smuggling & Censorship Records",
        "title": "Hong Kong Couriers, Manila Cover Change & 1856 Censorship Commission",
        "period": "1856–1891",
        "summary": (
            "Covers José Maria Basa's three sacks of 50 Noli copies via Hong Kong to Manila "
            "harbor, Manila bookshop sales with a changed cover, Fili copies sent to Hong Kong "
            "and near-total box confiscation, and Fr. Salvador Font's report to the 1856 "
            "Comisión Permanente de Censura—where the commission recommended a ban while "
            "sources differ on formal enforcement."
        ),
    },
]

RECEPTION_GROUPS = [
    {
        "group": "Spanish Colonial Authorities & Censorship Review",
        "stance": "Restriction, Fr. Font's Report & Contested Ban Enforcement",
        "points": [
            "Governor-General Terrero referred Noli Me Tángere to the Comisión Permanente de "
            "Censura (established 1856), where Fr. Salvador Font wrote the final report.",
            "The censorship commission recommended a ban, though sources differ on whether a "
            "formal ban was swiftly enforced or not formally enacted despite the recommendation.",
            "Authorities attempted to curb writings criticizing government and societal abuses, "
            "while boxed first-edition copies of El Filibusterismo shipped to Hong Kong were "
            "almost entirely confiscated.",
        ],
    },
    {
        "group": "Filipino Reformists, Smuggling Links & Nationalism",
        "stance": "Transnational Solidarity & Awakening Nationalism",
        "points": [
            "European hubs (Madrid, Paris, Wilhelmsfeld, Heidelberg, Brussels) and patrons "
            "Máximo Viola and Valentin Ventura enabled publication despite financial strain.",
            "Distribution through Hong Kong, Singapore, Basa's courier sacks to Manila harbor, "
            "and a Manila bookshop using a changed cover helped reach readers.",
            "Both novels played a pivotal role in awakening Filipino nationalism and exposing "
            "injustices under Spanish colonial rule.",
        ],
    },
]


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


@app.route("/")
def index():
    return render_template("index.html", active_page="index")


@app.route("/network")
def network():
    return render_template(
        "network.html",
        active_page="network",
        locations=NETWORK_LOCATIONS,
    )


@app.route("/censorship")
def censorship():
    return render_template(
        "censorship.html",
        active_page="censorship",
        cases=CENSORSHIP_CASES,
    )


@app.route("/archive")
def archive():
    return render_template(
        "archive.html",
        active_page="archive",
        sources=ARCHIVE_SOURCES,
    )


@app.route("/impact")
def impact():
    return render_template(
        "impact.html",
        active_page="impact",
        reception_groups=RECEPTION_GROUPS,
    )


if __name__ == "__main__":
    app.run(debug=False)