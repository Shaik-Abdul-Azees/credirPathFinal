import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="navbar">
      <h2>CreditPath AI</h2>
      <div>
        <Link to="/">Home</Link>
        <Link to="/predict">Predict</Link>
        <Link to="/about">About</Link>
        <Link to="/contact">Contact</Link>
      </div>
    </nav>
  );
}
