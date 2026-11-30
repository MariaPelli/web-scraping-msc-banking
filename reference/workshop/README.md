# Responsible collection and transfer exercises

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../../demos/README.md)

## Access, reuse and publication

Website accessibility, permission to collect, permission to retain and permission to redistribute are distinct questions. Identify the operator, approved interface, purpose, data categories and terms. Check the robots policy for automated clients, limit request volume and respect access blocks. Use a permitted export, request authorised access or choose another source if the intended activity cannot be supported. The Robots Exclusion Protocol communicates crawler preferences; it does not confer access rights. Publicly listed contact details can still identify people. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309)

| Context | Questions for a professional project |
|---|---|
| Switzerland | Do the data identify people? Which purpose and safeguards apply under the Federal Act on Data Protection? Which content or compilation may be protected under copyright, and what do the provider's terms allow? [FDPIC](https://www.edoeb.admin.ch/en/data-protection) · [Swiss copyright law](https://www.fedlex.admin.ch/eli/cc/1993/1798_1798_1798/en) |
| European Union | Examine the legal basis for processing personal data, database and copyright rights, lawful access, contractual conditions and rights reservations. The research exception in Article 3 and the broader TDM rule in Article 4 have different conditions. [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) · [DSM Directive](https://eur-lex.europa.eu/eli/dir/2019/790/oj/eng) |
| United States and cross-border use | Consider authorisation under the CFAA along with contract, copyright and applicable privacy law. Decisions such as *hiQ v. LinkedIn* address particular facts and claims. A conclusion about access alone does not decide republication rights elsewhere. [Ninth Circuit opinion](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf) |

**Example.** A comparison table makes published products easier to find, but aggregating only titles and prices can hide fees, eligibility conditions or important notices. Link back to the original page, state the observation date and preserve the context that affects interpretation.

## Visual and code-based tools

A visual scraper stores a selector graph. Start URLs lead to repeating links or containers; fields below a product node return scalars. A Python scraper makes the same relationships explicit in code. BeautifulSoup parses a supplied document. Selenium drives a browser and can click, scroll, wait or read the rendered page. A no-code preview is useful for checking the number and scope of matches before collecting a larger dataset.

![Selector graph for a visual catalogue scraper](../../figures/selectors.svg)

**Worked visual example.** The original workshop used IKEA Smart Home: create a sitemap with a starting category, add a repeating link selector for categories, follow subcategories, then add a repeating product selector. Under each product choose one name and one price. If the site splits francs and decimals into separate elements, inspect the parent cell that contains the complete amount. Preview matches at every level. Run the sitemap, export the rows and check the number of products and price units. The same method can be practised on the [book fixture](../../data/teaching/books/page-1.html) without depending on a retailer's current layout. [Web Scraper documentation](https://webscraper.io/documentation)

**Worked XPath example.** An illustrated car listing in the earlier workshop displayed CHF 47’490. Its copied absolute XPath named several numbered divs. A new wrapper would shift that path. Inspect the repeated listing node, find a price field within it, compare the selected value with the rendered price, and inspect a second listing. Preserve the currency and normalise the thousands separator in the export.

## Transfer exercises from the original workshop

For optional group practice, work in teams of three to five. Choose two cases, explain how the scraper collects the data, change one condition and report how you checked the result.

| Case | Question or variation |
|---|---|
| IKEA catalogue | Apply the selector graph to a second category, check duplicates and compare the distribution of prices. |
| CoinGecko | Add at least five more assets, hold quote currency constant and plot prices with labelled units. |
| Flickr | Collect metadata for at least 50 additional photos on one topic where permitted. If downloading image files, verify each licence, keep attribution and record the relevant IDs. |
| Books to Scrape | Select another category or attribute. Check whether list and detail pages expose different fields. |
| ECB | Choose another currency and, for a time plot, obtain a series of dated observations. |
| Directory extraction | The earlier Zurich/association directory case identified contact fields. Use a synthetic directory of organisational role addresses for practice. Inspect mail links and visible text and check for duplicates. |
| Market movers | The earlier Yahoo Finance case compared a most-active list using requests and a browser. Compare the same timestamp and sort order, record row counts and select the method supported by the actual response and permitted access. |

## Reading and provenance

- Maria Pelli / Maria Rothstein, ZHAW. *Web Scraping Workshop* and *Data Engineering: Data Generation and Acquisition* (HS26). The workshop structure, catalogue exercises, generation material and AI discussion are adapted into this English course.
- Gellrich, M. (2021). *Applied Data Science – Data Ingestion*, ZHAW. Heydt, M. (2018). *Python Web Scraping Cookbook*. Packt. VanderPlas, J. (2016). *Python Data Science Handbook*. O’Reilly.
- Reis, J. & Housley, M. (2022). *Fundamentals of Data Engineering*, chapter 5. Dehghani, Z. (2022). *Data Mesh*. Further architecture references from the source material include [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html), [Oracle microservices architecture](https://docs.oracle.com/en/solutions/learn-about-architecting-microservices/) and Dunn (2018), *Pull, don’t push*.
- Background references from the web scraping script include Raghuwanshi (2017), *How web browsers work*; Software Garden (2004), *What is RSS?*; TutorialsTeacher (2022), *What is Web API?*; Pro Web Scraping (2022), *Web scraping vs web crawling*. See also the [RSS specification](https://www.rssboard.org/rss-specification), [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model) and [XPath tutorial](https://docs.scrapy.org/en/latest/topics/selectors.html).

---

[Previous · Systems and CDC](../systems/README.md) | [Course overview](../../README.md)
