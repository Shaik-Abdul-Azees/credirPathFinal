export default function About() {
  return (
    <div className="page">
      <h2>About CreditPath AI</h2>

      <p>
        <strong>CreditPath AI</strong> is a machine learning–based web application
        designed to predict the risk of loan default for financial institutions.
        The system assists banks and lending organizations in making
        data-driven decisions by evaluating a borrower’s financial and credit
        profile.
      </p>

      <br />

      <p>
        The application uses a <strong>LightGBM (Light Gradient Boosting Machine)</strong>
        model trained on historical loan data containing demographic,
        employment, and credit-related attributes. LightGBM was selected due
        to its high performance, fast training time, and ability to handle
        complex, non-linear relationships in financial data.
      </p>

      <br />

      <p>
        The backend of the system is developed using <strong>FastAPI</strong>,
        which serves the trained machine learning model and exposes a REST API
        for real-time predictions. The frontend is built using
        <strong> React with Vite</strong>, providing a fast, responsive, and
        user-friendly interface for entering loan details and viewing results.
      </p>

      <br />

      <p>
        Users can input applicant information such as income, credit score,
        loan amount, employment details, and other financial indicators.
        Based on these inputs, the system predicts whether the applicant
        is at <strong>high risk</strong> or <strong>low risk</strong> of loan default
        and provides a probability score representing the level of risk.
      </p>

      <br />

      <p>
        <strong>CreditPath AI</strong> demonstrates the practical application of
        machine learning in the financial technology (FinTech) domain by
        combining data preprocessing, model training, backend deployment,
        and frontend integration into a complete end-to-end system.
      </p>
    </div>
  );
}
