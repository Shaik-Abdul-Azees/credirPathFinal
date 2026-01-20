import { useLocation, useNavigate } from "react-router-dom";

const featureNames = [
  "Age",
  "Income",
  "Loan Amount",
  "Credit Score",
  "Months Employed",
  "Number of Credit Lines",
  "Interest Rate (%)",
  "Loan Term (months)",
  "DTI Ratio",
  "Education",
  "Employment Type",
  "Marital Status",
  "Has Mortgage",
  "Has Dependents",
  "Loan Purpose",
  "Has Co-Signer"
];

export default function Result() {
  const location = useLocation();
  const navigate = useNavigate();

  // ✅ SAFETY CHECK
  if (!location.state) {
    return (
      <div className="page">
        <h2>No Result Available</h2>
        <p>Please submit the prediction form again.</p>
        <button onClick={() => navigate("/predict")}>
          Go to Predict Page
        </button>
      </div>
    );
  }

  const { result, features } = location.state;

  return (
    <div className="page">
      <h2>Prediction Result</h2>

      <h3>Input Feature Values</h3>
      <table border="1" cellPadding="8">
        <tbody>
          {featureNames.map((name, i) => (
            <tr key={i}>
              <td><b>{name}</b></td>
              <td>{features[i]}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h3 style={{ marginTop: "20px" }}>Model Output</h3>
      <p><b>Model Used:</b> {result.model_used}</p>
      <p>
        <b>Status:</b>{" "}
        {result.prediction === 1 ? "High Risk (Default)" : "Low Risk"}
      </p>
      <p><b>Risk Probability:</b> {result.risk_probability}%</p>
    </div>
  );
}
