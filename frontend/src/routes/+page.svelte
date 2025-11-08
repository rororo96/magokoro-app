<script lang="ts">
let time = 25 * 60;
let running = false;
let log = '';
let logs: string[] = [];
let summary = '';

function start() {
  if (!running) {
    running = true;
    countdown();
  }
}

function countdown() {
  if (!running) return;
  if (time > 0) {
    setTimeout(() => {
      time -= 1;
      countdown();
    }, 1000);
  }
}

async function submitLog() {
  const res = await fetch('/api/summary', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ text: log })
  });
  const data = await res.json();
  summary = data.summary;
  logs = [...logs, summary];
  log = '';
  time = 25 * 60;
  running = false;
}
</script>

<main>
  <h1>FocuSynth</h1>
  <div>
    {Math.floor(time / 60)}:{String(time % 60).padStart(2, '0')}
  </div>
  <button on:click={start} disabled={running}>Start</button>

  {#if !running && time !== 25 * 60}
    <textarea bind:value={log} placeholder="What did you accomplish?"></textarea>
    <button on:click={submitLog}>Summarize</button>
    {#if summary}
      <p>{summary}</p>
    {/if}
  {/if}

  <h2>Today's Summaries</h2>
  <ul>
    {#each logs as item}
      <li>{item}</li>
    {/each}
  </ul>
</main>
