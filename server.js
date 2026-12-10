const mongodb = require("mongodb");
const app = require("./app.js");
const http = require("http");

const connectionString = "";

const PORT = 3000;
const server = http.createServer(app);
server.listen(PORT, (err, data) => {
  if (err) {
    console.log("ERROR:", err);
  } else {
    console.log(
      `Server successfully running on port ${PORT}, http://localhost:${PORT}`,
    );
  }
});
