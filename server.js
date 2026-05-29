const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");

const app = express();

app.use(express.json());
app.use(cors());
app.use(express.static(".")); // serve frontend

// MongoDB connect
mongoose.connect("mongodb://127.0.0.1:27017/ecommerce")
.then(() => console.log("MongoDB Connected"))
.catch(err => console.log(err));

// test route
app.get("/api/test", (req, res) => {
    res.json({ message: "Server working" });
});

app.listen(3000, () => {
    console.log("Server running on http://localhost:3000");
});