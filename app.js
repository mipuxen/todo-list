const express = require("express");
const app = express();
// const client = "/client".db();

// 1-Entry part
app.use(express.static("public"));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// 2-Session part
// 3-Views part
app.set("views", "views");
app.set("view engine", "ejs");

// 4-Routing part
app.get("/", (req, res) => {
  res.render("todo");
  console.log("user entered /");
});

module.exports = app;
