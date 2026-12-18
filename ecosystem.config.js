module.exports = {
  apps: [
    {
      name: "tayana-radar-twin",
      script: "python",
      args: "-m radar_twin.dashboard_server --host 0.0.0.0 --port 8765",
      autorestart: true,
      watch: false,
      max_restarts: 10,
      restart_delay: 3000,
      env: {
        PORT: "8765"
      }
    }
  ]
};
