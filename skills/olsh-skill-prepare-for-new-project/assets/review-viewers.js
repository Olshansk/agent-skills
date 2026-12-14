// Standalone DOM viewers. Values and path names are text, never HTML.
const ReviewViewers = (() => {
  function node(tag, className, text = "") {
    const element = document.createElement(tag);
    element.className = className;
    element.textContent = text;
    return element;
  }

  function panel(host, label) {
    host.classList.add("rv");
    const toolbar = node("div", "rv-bar");
    const body = node("div", "rv-body");
    toolbar.append(node("strong", "", label));
    host.replaceChildren(toolbar, body);
    function action(title, handle) {
      const button = node("button", "", title);
      button.type = "button";
      button.onclick = () => handle(button);
      toolbar.append(button);
    }
    for (const [title, open] of [["Expand all", true], ["Collapse all", false]]) {
      action(title, () => body.querySelectorAll("details").forEach(d => d.open = open));
    }
    return {body, action};
  }

  function jsonRow(value, key, depth, comma) {
    const nested = value !== null && typeof value === "object";
    const row = node(nested ? "details" : "div", "rv-row");
    const start = nested ? node("summary", "") : row;
    if (key !== null) start.append(node("span", "rv-key", JSON.stringify(key)), ": ");
    if (!nested) {
      start.append(node("span", "rv-" + typeof value, JSON.stringify(value)), comma);
      return row;
    }
    const array = Array.isArray(value);
    const entries = Object.entries(value);
    const [left, right] = array ? ["[", "]"] : ["{", "}"];
    start.append(left, node("span", "rv-fold", " … " + entries.length + " " + right + comma));
    row.append(start);
    row.open = depth < 2;
    entries.forEach(([name, item], i) => {
      row.append(jsonRow(item, array ? null : name, depth + 1, i === entries.length - 1 ? "" : ","));
    });
    row.append(node("div", "rv-end", right + comma));
    return row;
  }

  function json(host, value, label = "JSON") {
    const {body, action} = panel(host, label);
    body.append(jsonRow(value, null, 0, ""));
    const text = JSON.stringify(value, null, 2);
    action("Copy JSON", async button => {
      try {
        await navigator.clipboard.writeText(text);
        button.textContent = "Copied";
        setTimeout(() => button.textContent = "Copy JSON", 1800);
      } catch {
        let area = host.querySelector("textarea");
        if (!area) {
          area = node("textarea", "", text);
          area.readOnly = true;
          area.setAttribute("aria-label", "Select and copy JSON");
          host.append(area);
        }
        area.select();
      }
    });
  }

  function tree(host, paths, label = "Files") {
    const {body} = panel(host, label);
    const folders = new Map([["", body]]);
    for (const path of paths) {
      let prefix = "";
      const parts = path.split("/");
      const file = parts.pop();
      for (const part of parts) {
        const parent = folders.get(prefix);
        prefix += part + "/";
        if (!folders.has(prefix)) {
          const dir = node("details", "rv-row rv-dir");
          dir.open = prefix.split("/").length <= 2;
          dir.append(node("summary", "", part + "/"));
          folders.set(prefix, dir);
          parent.append(dir);
        }
      }
      if (!file) continue;
      const type = file.includes(".") ? file.split(".").pop() : "file";
      const row = node("div", "rv-row rv-file");
      const badge = node("span", "rv-type", type);
      badge.dataset.type = type;
      row.append(badge, node("span", "", file));
      folders.get(prefix).append(row);
    }
  }
  return {json, tree};
})();
