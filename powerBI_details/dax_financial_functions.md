## Financial Functions: Analyzing Investments and Loans

Financial functions in DAX are used to perform common financial calculations, such as net present value, interest rates, and payments. These functions are particularly useful for financial analysts and for building financial models within Power BI.

### 1. Interest Rate Functions

*   **`RATE(<nper>, <pmt>, <pv>[, <fv>[, <type>[, <guess>]]])`**: Returns the interest rate per period of an annuity.
    *   **Example (Measure):** `Loan Interest Rate = RATE(Loan[Number of Payments], Loan[Payment Amount], Loan[Present Value])`

*   **`NPER(<rate>, <pmt>, <pv>[, <fv>[, <type>]])`**: Returns the number of periods for an investment based on periodic, constant payments and a constant interest rate.
    *   **Example (Measure):** `Loan Term in Periods = NPER(Loan[Interest Rate], Loan[Payment Amount], Loan[Present Value])`

### 2. Present and Future Value Functions

*   **`PV(<rate>, <nper>, <pmt>[, <fv>[, <type>]])`**: Returns the present value of an investment.
    *   **Example (Measure):** `Investment Present Value = PV(Investment[Rate], Investment[Periods], Investment[Payment])`

*   **`FV(<rate>, <nper>, <pmt>[, <pv>[, <type>]])`**: Returns the future value of an investment.
    *   **Example (Measure):** `Investment Future Value = FV(Investment[Rate], Investment[Periods], Investment[Payment])`

### 3. Payment Functions

*   **`PMT(<rate>, <nper>, <pv>[, <fv>[, <type>]])`**: Calculates the payment for a loan based on constant payments and a constant interest rate.
    *   **Example (Measure):** `Monthly Loan Payment = PMT(Loan[Monthly Rate], Loan[Total Months], Loan[Principal Amount])`

### 4. Depreciation Functions

*   **`SLN(<cost>, <salvage>, <life>)`**: Returns the straight-line depreciation of an asset for one period.
    *   **Example (Calculated Column):** `Asset Depreciation = SLN(Asset[Cost], Asset[Salvage Value], Asset[Useful Life])`

*   **`DB(<cost>, <salvage>, <life>, <period>[, <month>])`**: Returns the depreciation of an asset for a specified period using the fixed-declining balance method.

### 5. Net Present Value (NPV) and Internal Rate of Return (IRR)

*   **`XNPV(<rate>, <values>, <dates>)`**: Calculates the Net Present Value for a schedule of cash flows that is not necessarily periodic.
    *   **Key Use:** Evaluating the profitability of an investment with irregular cash flows.
    *   **Example (Measure):** `Project NPV = XNPV(Project[Discount Rate], ProjectCashFlows[Amount], ProjectCashFlows[Date])`

*   **`XIRR(<values>, <dates>[, <guess>])`**: Calculates the Internal Rate of Return for a schedule of cash flows that is not necessarily periodic.
    *   **Key Use:** Determining the discount rate at which the net present value of all cash flows (both positive and negative) from a particular project or investment equals zero.
    *   **Example (Measure):** `Project IRR = XIRR(ProjectCashFlows[Amount], ProjectCashFlows[Date])`

These financial functions enable robust financial modeling and analysis directly within your Power BI reports, allowing for complex investment and loan evaluations.