# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) (or [oxc](https://oxc.rs) when used in [rolldown-vite](https://vite.dev/guide/rolldown)) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.







/*The CreditPath AI model uses 16 input features that describe an applicant’s personal, financial, and credit behavior. These features help the LightGBM model learn patterns related to loan repayment risk.

1️⃣ Age
Description: Age of the loan applicant in years.

Type: Numerical

Why important: Younger applicants may have less credit history, while older applicants may have more financial stability.

2️⃣ Income
Description: Annual income of the applicant.

Type: Numerical

Why important: Higher income generally indicates a greater ability to repay loans.

3️⃣ Loan Amount
Description: Total loan amount requested by the applicant.

Type: Numerical

Why important: Larger loan amounts increase repayment burden and risk.

4️⃣ Credit Score
Description: Credit score representing the applicant’s creditworthiness.

Type: Numerical

Typical range: 300–850

Why important: One of the strongest indicators of default risk.

5️⃣ Months Employed
Description: Number of months the applicant has been employed.

Type: Numerical

Why important: Longer employment history suggests stable income.

6️⃣ Number of Credit Lines
Description: Total number of active credit lines.

Type: Numerical

Why important: Indicates credit exposure and borrowing behavior.

7️⃣ Interest Rate
Description: Interest rate applied to the loan.

Type: Numerical

Unit: Percentage (%)

Why important: Higher interest rates increase monthly payments and default risk.

8️⃣ Loan Term
Description: Duration of the loan.

Type: Numerical

Unit: Months

Why important: Longer terms reduce monthly payments but increase long-term risk.

9️⃣ Debt-to-Income Ratio (DTI)
Description: Ratio of total monthly debt payments to monthly income.

Type: Numerical

Range: 0.0 – 1.0

Why important: Higher DTI indicates financial stress.

🔟 Education Level
Description: Educational qualification of the applicant.

Type: Categorical (Encoded)

Encoding:

ini
Copy code
0 = High School
1 = Bachelor’s
2 = Master’s
3 = PhD
Why important: Education level often correlates with income stability.

1️⃣1️⃣ Employment Type
Description: Type of employment.

Type: Categorical (Encoded)

Encoding:

ini
Copy code
0 = Unemployed
1 = Full-time
2 = Self-employed
3 = Part-time
Why important: Employment type affects income consistency.

1️⃣2️⃣ Marital Status
Description: Marital status of the applicant.

Type: Categorical (Encoded)

Encoding:

ini
Copy code
0 = Single
1 = Married
2 = Divorced
Why important: Married applicants may have shared financial responsibilities.

1️⃣3️⃣ Has Mortgage
Description: Whether the applicant has an existing mortgage.

Type: Binary

Encoding:

ini
Copy code
0 = No
1 = Yes
Why important: Existing mortgages increase debt obligations.

1️⃣4️⃣ Has Dependents
Description: Whether the applicant has financial dependents.

Type: Binary

Encoding:

ini
Copy code
0 = No
1 = Yes
Why important: Dependents increase monthly expenses.

1️⃣5️⃣ Loan Purpose
Description: Purpose for which the loan is taken.

Type: Categorical (Encoded)

Encoding:

ini
Copy code
0 = Auto
1 = Business
2 = Education
3 = Home
4 = Other
Why important: Some loan purposes have higher default risk than others.

1️⃣6️⃣ Has Co-Signer
Description: Whether the loan has a co-signer.

Type: Binary

Encoding:

ini
Copy code
0 = No
1 = Yes
Why important: A co-signer reduces default risk by sharing responsibility.

🧠 How These Features Work Together
The LightGBM model evaluates all 16 features simultaneously to:

Identify complex patterns

Capture non-linear relationships

Produce an accurate loan default risk prediction

The final output includes:

Risk classification (High Risk / Low Risk)

Risk probability (%)