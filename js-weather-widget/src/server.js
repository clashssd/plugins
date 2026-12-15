// Weather Widget — JS demo plugin
// Starts a local HTTP server that serves the widget UI.
const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 0; // let OS pick a free port
const uiDir = path.join(__dirname, '..', 'ui');

const server = http.createServer((req, res) => {
  if (req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: true, plugin: 'js-weather-widget', port: server.address().port }));
    return;
  }

  // Serve the UI
  let file = path.join(uiDir, req.url === '/' ? 'index.html' : req.url);
  const ext = path.extname(file);
  const mime = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };

  fs.readFile(file, (err, data) => {
    if (err) {
      res.writeHead(404);
      res.end('Not found');
      return;
    }
    res.writeHead(200, { 'Content-Type': mime[ext] || 'application/octet-stream' });
    res.end(data);
  });
});

server.listen(PORT, () => {
  const port = server.address().port;
  // Write port to a file the UI can discover
  fs.writeFileSync(path.join(__dirname, '..', 'port.txt'), String(port));
  console.log(`Weather Widget listening on port ${port}`);
});

process.on('SIGTERM', () => {
  console.log('Shutting down Weather Widget');
  server.close(() => process.exit(0));
});
