const form = document.getElementById("form");
const line = document.getElementById("line");
const verdict = document.getElementById("verdict");
const detail = document.getElementById("detail");
const marker = document.getElementById("marker");
const fields = ["total_actions", "top_action_share", "login_days", "links_126"];

let score = null;

// Draw the test players: people go up from the middle and bots go down.
function drawChart() {
  let bars = "";
  const sides = [[pageData.humans, "#2f62d9", -1], [pageData.cheaters, "#cf2360", 1]];
  for (const [counts, color, direction] of sides) {
    const biggest = Math.max(...counts);
    counts.forEach((count, i) => {
      // The square root keeps the small groups visible.
      const height = Math.sqrt(count / biggest) * 115;
      const y = direction === -1 ? 130 - height : 130;
      bars += `<rect x="${i * 10 + 1}" y="${y}" width="8" height="${height}" fill="${color}" opacity="0.75"/>`;
    });
  }
  document.getElementById("chart").innerHTML = bars;
}

// Put the numbers of the chosen player in the form.
function fillForm() {
  const player = pageData.players[form.player.value];
  for (const field of fields) {
    const value = field === "top_action_share" ? player[field] * 100 : player[field];
    form[field].value = Math.round(value * 10) / 10;
  }
}

// Send the form to Flask and get the score.
async function checkPlayer() {
  const data = { player: form.player.value };
  for (const field of fields) data[field] = form[field].value;
  data.top_action_share = data.top_action_share / 100;
  try {
    const response = await fetch("/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const answer = await response.json();
    if (!response.ok) throw new Error(answer.error);
    score = answer.score;
    showResult();
  } catch (error) {
    score = null;
    marker.hidden = true;
    verdict.textContent = "The player was not checked";
    verdict.className = "";
    detail.textContent = error instanceof TypeError ? "The website is not running. Open run_app.bat again." : error.message;
  }
}

function showResult() {
  const limit = Number(line.value);
  document.getElementById("ban").style.left = limit * 100 + "%";

  // Count the test players on the right side of the ban line.
  const first = Math.round(limit * 100);
  const add = (counts) => counts.slice(first).reduce((sum, count) => sum + count, 0);
  const all = (counts) => counts.reduce((sum, count) => sum + count, 0);
  const show = (counts) => `${add(counts).toLocaleString("en")} of ${all(counts).toLocaleString("en")}`;
  document.getElementById("line-value").textContent = first;
  document.getElementById("caught").textContent = show(pageData.cheaters);
  document.getElementById("wrong").textContent = show(pageData.humans);

  if (score === null) return;
  const flagged = score >= limit;
  marker.hidden = false;
  marker.style.left = score * 100 + "%";
  verdict.textContent = flagged ? "Plays like a bot" : "Plays like a person";
  verdict.className = flagged ? "cheater" : "human";
  detail.textContent = `Cheat score ${(score * 100).toFixed(2)} of 100.`;
}

form.player.addEventListener("change", () => { fillForm(); checkPlayer(); });
form.addEventListener("submit", (event) => { event.preventDefault(); checkPlayer(); });
line.addEventListener("input", showResult);

line.value = pageData.threshold;
drawChart();
fillForm();
showResult();
checkPlayer();
