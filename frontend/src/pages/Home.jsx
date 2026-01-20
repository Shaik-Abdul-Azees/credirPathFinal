import "./Home.css";

export default function Home() {
  return (
    <div className="home-container">
      <div className="overlay">
        <div className="home-content">
          <h1>CreditPath AI</h1>
          <p className="subtitle">
            Intelligent Loan Default Prediction & Risk Analysis System
          </p>

          <div className="card-container">
            <div className="info-card">
              <h3>📊 Problem Statement</h3>
              <p>
                Financial institutions face high risk due to loan defaults.
                Manual credit assessment is slow, inconsistent, and error-prone.
              </p>
            </div>

            <div className="info-card">
              <h3>🤖 Solution</h3>
              <p>
                CreditPath AI uses a LightGBM machine learning model to analyze
                borrower data and predict loan default risk in real time.
              </p>
            </div>

            <div className="info-card">
              <h3>⚙️ Technology Stack</h3>
              <p>
                Frontend: React + Vite<br />
                Backend: FastAPI<br />
                Model: LightGBM
              </p>
            </div>

            <div className="info-card">
              <h3>🎯 Outcome</h3>
              <p>
                Helps banks make data-driven decisions, reduce losses,
                and improve loan recovery strategies.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
