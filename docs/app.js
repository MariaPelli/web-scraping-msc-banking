"use strict";

function startBudget(data) {
  const el = (id) => document.getElementById(id);
  const books = data.books;
  const basket = new Set(data.mode === "sample" ? data.shortlist : []);
  const numerator = BigInt(data.rates.numerator);
  const denominator = BigInt(data.rates.denominator);
  const formatter = new Intl.NumberFormat("en-CH", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });

  function chfCents(pence) {
    // Both currencies have 100 minor units. Round the exact basket conversion once.
    return Number(
      (2n * BigInt(pence) * numerator + denominator) / (2n * denominator),
    );
  }
  function money(code, cents) {
    return code + " " + formatter.format(cents / 100);
  }
  function node(tag, text, className) {
    const result = document.createElement(tag);
    result.textContent = text;
    if (className) result.className = className;
    return result;
  }
  function budgetCents() {
    const value = el("budget").value;
    if (!/^\d+(\.\d{1,2})?$/.test(value)) return null;
    const [francs, cents = ""] = value.split(".");
    const amount = Number(francs) * 100 + Number(cents.padEnd(2, "0"));
    return Number.isSafeInteger(amount) ? amount : null;
  }
  function update() {
    const focused = document.activeElement.id;
    const current = books.filter((book) => basket.has(book.id));
    const pence = current.reduce((total, book) => total + book.pence, 0);
    const total = chfCents(pence);
    const budget = budgetCents();
    const min = Number(el("rating").value);
    const fit = el("fit").checked;
    const visible = books.filter(
      (book) =>
        book.rating >= min &&
        (!fit ||
          basket.has(book.id) ||
          (book.available &&
            budget !== null &&
            chfCents(pence + book.pence) <= budget)),
    );
    el("coverage").textContent =
      visible.length + " of " + books.length + " books shown";
    el("list").replaceChildren();
    if (!visible.length)
      el("list").append(node("p", "No books match these filters.", "empty"));
    for (const book of visible) {
      const line = node("div", "", "book");
      const label = node("label", "");
      const check = document.createElement("input");
      check.type = "checkbox";
      check.id = "book-" + books.indexOf(book);
      check.checked = basket.has(book.id);
      check.disabled = !book.available;
      check.addEventListener("change", () => {
        if (check.checked) basket.add(book.id);
        else basket.delete(book.id);
        update();
      });
      const caption = node("span", "");
      caption.append(
        node("strong", book.title),
        node(
          "small",
          book.rating +
            " / 5 stars · " +
            (book.available ? "Available" : "Out of stock"),
        ),
      );
      label.append(check, caption);
      line.append(
        label,
        node("span", formatter.format(book.pence / 100), "price"),
      );
      el("list").append(line);
    }
    el("basket-lines").replaceChildren();
    el("source-lines").replaceChildren();
    if (!current.length)
      el("basket-lines").append(node("p", "Your basket is empty.", "empty"));
    for (const book of current) {
      const line = node("div", "", "basket-line");
      const button = node("button", "Remove", "remove");
      button.type = "button";
      button.setAttribute("aria-label", "Remove " + book.title);
      button.addEventListener("click", () => {
        basket.delete(book.id);
        update();
        (el("book-" + books.indexOf(book)) || el("budget")).focus();
      });
      line.append(node("span", book.title), button);
      el("basket-lines").append(line);
      const listing = new URL(book.page);
      const source =
        data.mode === "sample"
          ? data.catalogueSource + listing.pathname
          : listing.href;
      el("source-lines").append(
        node(
          "li",
          book.title + " · " + money("GBP", book.pence) + " · " + source,
        ),
      );
    }
    el("clear").disabled = current.length === 0;
    el("gbp").textContent = money("GBP", pence);
    el("total").textContent = money("CHF", total);
    const over = budget !== null && total > budget;
    document.querySelector(".basket").classList.toggle("over", over);
    let message =
      "Enter a non-negative CHF budget with up to two decimal places.";
    if (budget !== null)
      message =
        money("CHF", Math.abs(budget - total)) +
        (over ? " over budget" : " remaining");
    el("balance").textContent = message;
    const share =
      budget > 0 ? Math.min(100, (100 * total) / budget) : over ? 100 : 0;
    el("bar").style.width = share + "%";
    el("meter").setAttribute(
      "aria-label",
      money("CHF", total) + " spent. " + message,
    );
    el("formula").textContent =
      money("GBP", pence) +
      " × " +
      data.rates.chf +
      " ÷ " +
      data.rates.gbp +
      " = " +
      money("CHF", total);
    if (focused && document.activeElement === document.body)
      el(focused)?.focus();
  }

  el("mode").textContent =
    data.mode === "sample" ? "Synthetic teaching data" : "Live-source snapshot";
  el("source-books").textContent =
    "Catalogue: " +
    data.catalogueSource +
    ". " +
    data.pages +
    " pages, " +
    data.observations +
    " observations, " +
    books.length +
    " distinct books. " +
    (data.stop === "page_limit"
      ? "The two-page limit was reached; more pages exist."
      : "The catalogue has no further page.") +
    " Retrieved " +
    data.catalogueRetrieved +
    ".";
  el("source-fx").textContent =
    "Exchange rates: " +
    data.rateSource +
    ". Reference date " +
    data.rates.day +
    ", retrieved " +
    data.ratesRetrieved +
    ". One EUR buys " +
    data.rates.gbp +
    " GBP or " +
    data.rates.chf +
    " CHF.";
  el("clear").addEventListener("click", () => {
    basket.clear();
    update();
  });
  el("rating").addEventListener("change", update);
  el("fit").addEventListener("change", update);
  el("budget").addEventListener("input", update);
  el("workspace").hidden = false;
  update();
}

try {
  startBudget(window.BOOK_BUDGET);
} catch (error) {
  document.getElementById("workspace").hidden = true;
  document.getElementById("error").hidden = false;
  document.getElementById("error").textContent =
    "The catalogue could not be loaded. Keep the app files together and rebuild data.js from the two scraper exports.";
  console.error(error);
}
