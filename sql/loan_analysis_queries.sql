
-- Banking Loan & Credit Risk Analysis
-- SQL Business Analysis Queries

-- 1. Total Loan Applications
SELECT COUNT(*) AS Total_Applications
FROM loan_data;


-- 2. Total Defaults
SELECT SUM(Default) AS Total_Defaults
FROM loan_data;


-- 3. Overall Default Rate
SELECT
    ROUND(AVG(Default) * 100, 2) AS Default_Rate_Percentage
FROM loan_data;


-- 4. Default Rate by Loan Purpose
SELECT
    LoanPurpose,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY LoanPurpose
ORDER BY Default_Rate DESC;


-- 5. Default Rate by Employment Type
SELECT
    EmploymentType,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY EmploymentType
ORDER BY Default_Rate DESC;


-- 6. Default vs Non-Default Financial Comparison
SELECT
    Default,
    ROUND(AVG(Income), 2) AS Average_Income,
    ROUND(AVG(LoanAmount), 2) AS Average_LoanAmount,
    ROUND(AVG(CreditScore), 2) AS Average_CreditScore,
    ROUND(AVG(InterestRate), 2) AS Average_InterestRate,
    ROUND(AVG(DTIRatio), 2) AS Average_DTI
FROM loan_data
GROUP BY Default;


-- 7. Default Rate by Education
SELECT
    Education,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY Education
ORDER BY Default_Rate DESC;


-- 8. Default Rate by Loan Term
SELECT
    LoanTerm,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY LoanTerm
ORDER BY Default_Rate DESC;


-- 9. Default Rate by Mortgage Status
SELECT
    HasMortgage,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY HasMortgage;


-- 10. Default Rate by Co-Signer Status
SELECT
    HasCoSigner,
    COUNT(*) AS Applicants,
    ROUND(AVG(Default) * 100, 2) AS Default_Rate
FROM loan_data
GROUP BY HasCoSigner;
