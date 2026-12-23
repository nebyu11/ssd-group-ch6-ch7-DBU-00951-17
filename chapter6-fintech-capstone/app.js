// Zero-dependency secure Node.js HTTP service for the Chapter 6 Fintech Capstone
const http = require('node:http');

function calculateFee(amount) {
  const value = Number(amount);
  if (!Number.isFinite(value) || value <= 0) {
    throw new RangeError('Amount must be a positive finite number');
  }
  return Number((value * 0.015).toFixed(2));
}

function createServer() {
  return http.createServer((req, res) => {
    const url = new URL(req.url || '/', 'http://localhost');
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('X-Frame-Options', 'DENY');

    if (url.pathname === '/health') {
      res.writeHead(200);
      return res.end(JSON.stringify({ status: 'ok', service: 'fintech-capstone' }));
    }

    if (url.pathname === '/fee') {
      try {
        const fee = calculateFee(url.searchParams.get('amount'));
        res.writeHead(200);
        return res.end(JSON.stringify({ amount: Number(url.searchParams.get('amount')), fee }));
      } catch (err) {
        res.writeHead(400);
        return res.end(JSON.stringify({ error: err.message }));
      }
    }

    res.writeHead(404);
    return res.end(JSON.stringify({ error: 'Not found' }));
  });
}

if (require.main === module) {
  const port = Number(process.env.PORT || 3000);
  createServer().listen(port, () => console.log(`Fintech Capstone listening on :${port}`));
}

module.exports = { calculateFee, createServer };
