import { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";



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
  "Education (0–3)",
  "Employment Type (0–3)",
  "Marital Status (0–2)",
  "Has Mortgage (0/1)",
  "Has Dependents (0/1)",
  "Loan Purpose (0–4)",
  "Has Co-Signer (0/1)"
];

export default function Predict() {
  const navigate = useNavigate();
  const [values, setValues] = useState(Array(16).fill(""));

  const handleChange = (index, value) => {
    const updated = [...values];
    updated[index] = value;
    setValues(updated);
  };

  const handlePredict = async (e) => {
    e.preventDefault(); // 🔥 VERY IMPORTANT

    try {
      // Convert to numbers
      const features = values.map((v) => Number(v));

      // Validation
      if (features.some((v) => isNaN(v))) {
        alert("Please fill ALL fields with valid numbers.");
        return;
      }

      // Call backend
      const res = await axios.post("http://localhost:5173", {
        features,
      });

      console.log("Backend response:", res.data); // 🔍 DEBUG

      // Navigate to result page
      navigate("/result", {
        state: {
          result: res.data,
          features,
        },
      });
    } catch (error) {
      console.error("Prediction error:", error);
      alert("Prediction failed. Check backend is running.");
    }
  };

  return (
    <div className="page">
      <h2>Enter Loan Details</h2>

      <form onSubmit={handlePredict}>
        <div className="grid">
          {featureNames.map((name, i) => (
            <input
              key={i}
              placeholder={name}
              value={values[i]}
              onChange={(e) => handleChange(i, e.target.value)}
            />
          ))}
        </div>

        <button type="submit">Predict Risk</button>
      </form>
    </div>
  );
}
