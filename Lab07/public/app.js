// The page and the API share one URL, so relative paths work locally and when deployed.
const API = "";
const form = document.getElementById("car-form");
const result = document.getElementById("result");
const modelSelect = document.getElementById("model");

async function loadOptions() {
  try {
    const res = await fetch(API + "/options");
    const opts = await res.json();
    modelSelect.innerHTML = opts.model.map(m => `<option>${m}</option>`).join("");
  } catch (e) {
    result.innerHTML = '<div class="error">Could not load car choices. Is the API running?</div>';
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const btn = form.querySelector("button");
  btn.disabled = true;
  result.textContent = "Calculating...";
  const body = {
    model: modelSelect.value,
    year: Number(document.getElementById("year").value),
    km_driven: Number(document.getElementById("km").value),
    fuel: document.getElementById("fuel").value,
  };
  try {
    const res = await fetch(API + "/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (!res.ok) {
      const msgs = (data.detail || []).map(d => `${d.loc.slice(-1)[0]}: ${d.msg}`).join("<br>");
      result.innerHTML = `<div class="error">Please fix: <br>${msgs || "invalid input"}</div>`;
    } else {
      result.innerHTML = `<div class="card">
        <div class="price">${data.estimated_price_lakh} lakh</div>
        <div>about Rs. ${data.estimated_price_pkr.toLocaleString()}</div>
        <div>Likely range: ${data.low_lakh} &ndash; ${data.high_lakh} lakh</div>
        <small>${data.note}</small></div>`;
    }
  } catch (e) {
    result.innerHTML = '<div class="error">Could not reach the server. Try again.</div>';
  } finally {
    btn.disabled = false;
  }
});

loadOptions();
