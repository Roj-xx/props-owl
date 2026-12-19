// Starts the refresh workflow on time: GitHub's own schedule runs hours late (docs/ops.md, "Timer").
// GitHub's schedule stays on as a backup, so a failure here only means late updates.
const URL = 'https://api.github.com/repos/Roj-xx/props-owl/actions/workflows/refresh.yml/dispatches';

export default {
  async scheduled({ cron }, { GITHUB_TOKEN }) {
    const response = await fetch(URL, {
      method: 'POST',
      headers: {
        accept: 'application/vnd.github+json',
        authorization: `Bearer ${GITHUB_TOKEN}`,
        'user-agent': 'propsowl-timer', // GitHub refuses a request without one
      },
      body: JSON.stringify({ ref: 'main', inputs: { slot: cron } }),
    });
    if (!response.ok) throw new Error(`GitHub answered ${response.status}`);
  },
};
