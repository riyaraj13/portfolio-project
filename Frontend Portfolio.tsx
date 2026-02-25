import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";

// Tell React that root is definitely not null
const root = ReactDOM.createRoot(document.getElementById("root")!);

root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);