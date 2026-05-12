"""
FIN303 Exam Practice 3 — Question Bank
All 31 questions parsed from the exam practice DOCX.
Covers Chapters 8, 9, 10, and 11.
"""

QUESTIONS = [
    {
        "id": 1,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "You observe the following information regarding Company X and Company Y:\n\nCompany X has a higher expected mean return than Company Y.\nCompany X has a lower standard deviation than Company Y.\nCompany X has a higher beta than Company Y.\n\n\tGiven this information, which of the following statements is most correct?",
        "options": [
            "Company X has a lower coefficient of variation than Company Y",
            "Company X has more company-specific risk than Company Y.",
            "Company X is a better stock to buy than Company Y.",
            "Statements a and b are correct."
        ],
        "correct": 0,
        "explanation": "Statement a is correct, since the coefficient of variation is equal to the standard deviation divided by the mean."
    },
    {
        "id": 2,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "Stock A has a beta of 1.5 and Stock B has a beta of 0.5.  Which of the following statements must be true about these securities?  (Assume the market is in equilibrium.)",
        "options": [
            "When held in isolation, Stock A has greater risk than Stock B.",
            "Stock B would be a more desirable addition to a portfolio than Stock A.",
            "Stock A would be a more desirable addition to a portfolio than Stock B.",
            "The expected return on Stock A will be greater than that on Stock B."
        ],
        "correct": 3,
        "explanation": "Because Stock A has a higher beta (1.5 vs 0.5), it carries more market risk. According to the CAPM, higher beta requires a higher expected return to compensate investors for the additional risk."
    },
    {
        "id": 3,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "Over the past 75 years, we have observed that investments with higher average annual returns also tend to have the highest standard deviations in their annual returns.  This observation supports the notion that there is a positive correlation between risk and return.  Which of the following lists correctly ranks investments from having the highest returns and risk to those with the lowest returns and risk?",
        "options": [
            "Small-company stocks, large-company stocks, long-term corporate bonds, long-term government bonds, U.S. Treasury bills.",
            "Small-company stocks, long-term corporate bonds, large-company stocks, long-term government bonds, U.S. Treasury bills.",
            "Large-company stocks, small-company stocks, long-term corporate bonds, U.S. Treasury bills, long-term government bonds.",
            "U.S. Treasury bills, long-term government bonds, long-term corporate bonds, small-company stocks, large-company stocks."
        ],
        "correct": 0,
        "explanation": "The correct answer is statement a.  Stocks are riskier than bonds, with stocks in small companies being riskier than stocks in larger companies. From there, corporate bonds are riskier than government bonds, and longer-term government bonds are riskier than shorter-term ones."
    },
    {
        "id": 4,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "The risk-free rate is 6 percent.  Stock A has a beta of 1.0, while Stock B has a beta of 2.0.  The market risk premium (kM \u2013 kRF) is positive. Which of the following statements is most correct?",
        "options": [
            "Stock B\u2019s required rate of return is twice that of Stock A.",
            "If Stock A\u2019s required return is 11 percent, the market risk premium is 5 percent.",
            "If the risk-free rate increases (but the market risk premium stays unchanged), Stock B\u2019s required return will increase by more than Stock A\u2019s.",
            "Statements b and c are correct."
        ],
        "correct": 1,
        "explanation": "The CAPM is written as:  ks = kRF + (kM \u2013 kRF)b.  Statement a is false based on the CAPM equation.  Statement b is correct on the basis of the CAPM equation.  Statement c is false; the required returns will increase by the same amount."
    },
    {
        "id": 5,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "Assume that the risk-free rate is 5 percent. Which of the following statements is most correct?",
        "options": [
            "If a stock\u2019s beta doubles, the stock\u2019s required return will also double.",
            "If a stock\u2019s beta is less than 1.0, the stock\u2019s required return is less than 5 percent.",
            "If a stock has a negative beta, the stock\u2019s required return is less than 5 percent.",
            "All of the statements above are correct."
        ],
        "correct": 2,
        "explanation": "The correct answer is statement c.  Here, the required rate is ks = 5% + b  RPM. If a stock\u2019s beta doubles, b becomes 2b.  So, ks = 5% + 2b  RPM.  But doubling its required return would require the equation to be 2(5% + b  RPM) = 10% + 2b  RPM.  So, statement a is incorrect.  Statement b would be correct only if the beta coefficient were negative. Therefore, statement b is incorrect.  Statement c is correct.  If b < 0 and RPM > 0, then (b  RPM) < 0. So, ks < 5%."
    },
    {
        "id": 6,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "The risk-free rate of interest, kRF, is 6 percent.  The overall stock market has an expected return of 12 percent.  Hazlett, Inc. has a beta of 1.2.  What is the required return of Hazlett, Inc. stock?",
        "options": [
            "12.0%",
            "12.2%",
            "12.8%",
            "13.2%"
        ],
        "correct": 3,
        "explanation": "ks = kRF + (kM - kRF)b\n   = 6% + (12% - 6%)1.2\n   = 13.2%."
    },
    {
        "id": 7,
        "chapter": 8,
        "topic": "Chapter 8 Concept",
        "question": "A stock has an expected return of 12.25 percent.  The beta of the stock is 1.15 and the risk-free rate is 5 percent.  What is the market risk premium?",
        "options": [
            "1.30%",
            "6.50%",
            "15.00%",
            "6.30%"
        ],
        "correct": 3,
        "explanation": "12.25% = 5% + (RPM)1.15\n 7.25% = (RPM)1.15\n   RPM = 6.3043%  6.30%."
    },
    {
        "id": 8,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "If D1 = $2.00, g (which is constant) = 6%, and P0 = $40, what is the stock\u2019s expected capital gains yield for the coming year?",
        "options": [
            "5.2%",
            "5.4%",
            "5.6%",
            "6.0%"
        ],
        "correct": 3,
        "explanation": "For a constant growth stock, the expected capital gains yield is equal to the constant growth rate (g). Since g = 6%, the expected capital gains yield is also 6%."
    },
    {
        "id": 9,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "The Lashgari Company is expected to pay a dividend of $1 per share at the end of the year, and that dividend is expected to grow at a constant rate of 5% per year in the future.  The company's beta is 1.2, the market risk premium is 5%, and the risk-free rate is 3%.  What is the company's current stock price?",
        "options": [
            "$15.00",
            "$20.00",
            "$25.00",
            "$30.00"
        ],
        "correct": 2,
        "explanation": "First find the required return: ks = 3% + 1.2 * 5% = 9%. Then find the price: P0 = D1 / (ks - g) = 1 / (0.09 - 0.05) = 1 / 0.04 = $25.00."
    },
    {
        "id": 10,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "McKenna Motors is expected to pay a $1.00 per-share dividend at the end of the year (D1 = $1.00).  The stock sells for $20 per share and its required rate of return is 11 percent.  The dividend is expected to grow at a constant rate, g, forever.  What is the growth rate, g, for this stock?",
        "options": [
            "5%",
            "6%",
            "7%",
            "8%"
        ],
        "correct": 1,
        "explanation": "ks = D1/P0 + g\ng  = ks - D1/P0\ng  = 0.11 - $1/$20 = 0.06 = 6%."
    },
    {
        "id": 11,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "The last dividend paid by Klein Company was $1.00.  Klein\u2019s growth rate is expected to be a constant 5 percent for 2 years, after which dividends are expected to grow at a rate of 10 percent forever.  Klein\u2019s required rate of return on equity (ks) is 12 percent.  What is the current price of Klein\u2019s common stock?",
        "options": [
            "$21.00",
            "$33.33",
            "$42.25",
            "$50.16"
        ],
        "correct": 3,
        "explanation": "Numerical solution:\nP0 =  +  = $50.16."
    },
    {
        "id": 12,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "You must estimate the intrinsic value of Gallovits Technologies\u2019 stock.  Gallovits\u2019s end-of-year free cash flow (FCF) is expected to be $25 million, and it is expected to grow at a constant rate of 8.5% a year thereafter.  The company\u2019s WACC is 11%.  Gallovits has $200 million of long-term debt plus preferred stock, and there are 30 million shares of common stock outstanding.  What is Gallovits' estimated intrinsic value per share of common stock?",
        "options": [
            "$22.67",
            "$24.00",
            "$25.33",
            "$26.67"
        ],
        "correct": 3,
        "explanation": "Firm Value = FCF1 / (WACC - g) = 25 / (0.11 - 0.085) = 25 / 0.025 = $1,000 million. Equity Value = Firm Value - Debt & Pref = 1000 - 200 = $800 million. Price per share = 800 / 30 = $26.67."
    },
    {
        "id": 13,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "Which of the following statements is CORRECT?",
        "options": [
            "The constant growth model is often appropriate for evaluating start-up companies that do not have a stable history of growth but are expected to reach stable growth within the next few years.",
            "If a stock has a required rate of return rs = 12% and its dividend is expected to grow at a constant rate of 5%, this implies that the stock\u2019s dividend yield is also 5%.",
            "The stock valuation model, P0 = D1/(rs - g), can be used to value firms whose dividends are expected to decline at a constant rate, i.e., to grow at a negative rate.",
            "The price of a stock is the present value of all expected future dividends, discounted at the dividend growth rate."
        ],
        "correct": 2,
        "explanation": "The constant growth model can accommodate a negative growth rate (decline). For instance, if dividends are declining at a constant 5% rate, g = -5%, making the denominator rs - (-0.05) = rs + 0.05."
    },
    {
        "id": 14,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "Which of the following statements is CORRECT, assuming stocks are in equilibrium?",
        "options": [
            "The dividend yield on a constant growth stock must equal its expected total return minus its expected capital gains yield.",
            "Assume that the required return on a given stock is 13%. If the stock\u2019s dividend is growing at a constant rate of 5%, its expected dividend yield is 5% as well.",
            "A stock\u2019s dividend yield can never exceed its expected growth rate.",
            "A required condition for one to use the constant growth model is that the stock\u2019s expected growth rate exceeds its required rate of return."
        ],
        "correct": 0,
        "explanation": "Total return = Dividend Yield + Capital Gains Yield. Rearranging this, Dividend Yield = Total Return - Capital Gains Yield."
    },
    {
        "id": 15,
        "chapter": 9,
        "topic": "Chapter 9 Concept",
        "question": "The required returns of Stocks X and Y are rX = 10% and rY = 12%.  Which of the following statements is CORRECT?",
        "options": [
            "If the market is in equilibrium, and if Stock Y has the lower expected dividend yield, then it must have the higher expected growth rate.",
            "If Stock Y and Stock X have the same dividend yield, then Stock Y must have a lower expected capital gains yield than Stock X.",
            "If Stock X and Stock Y have the same current dividend and the same expected dividend growth rate, then Stock Y must sell for a higher price.",
            "The stocks must sell for the same price."
        ],
        "correct": 0,
        "explanation": "In equilibrium, expected total return (r) equals dividend yield plus expected growth rate. Since rY (12%) > rX (10%), if Stock Y has a lower dividend yield, its expected growth rate must be higher to make up the difference."
    },
    {
        "id": 16,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "Campbell Co. is trying to estimate its weighted average cost of capital (WACC).  Which of the following statements is most correct?",
        "options": [
            "The after-tax cost of debt is generally cheaper than the after-tax cost of equity.",
            "Since retained earnings are readily available, the cost of retained earnings is generally lower than the cost of debt.",
            "The after-tax cost of debt is generally more expensive than the before-tax cost of debt.",
            "Statements a and c are correct."
        ],
        "correct": 0,
        "explanation": "Debt is typically the cheapest source of capital because it is the least risky for investors (they are paid first in bankruptcy) and interest payments are tax-deductible."
    },
    {
        "id": 17,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "Wyden Brothers has no retained earnings.  The company uses the CAPM to calculate the cost of equity capital.  The company\u2019s capital structure consists of common stock, preferred stock, and debt.  Which of the following events will reduce the company\u2019s WACC?",
        "options": [
            "A reduction in the market risk premium.",
            "An increase in the flotation costs associated with issuing new common stock.",
            "An increase in the company\u2019s beta.",
            "An increase in expected inflation."
        ],
        "correct": 0,
        "explanation": "Statement a is true; the other statements are false.  If RPM decreases, the cost of equity will be reduced.  Answers b through e will all increase the company\u2019s WACC."
    },
    {
        "id": 18,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "Schalheim Sisters Inc. has always paid out all of its earnings as dividends, hence the firm has no retained earnings.  This same situation is expected to persist in the future.  The company uses the CAPM to calculate its cost of equity, its target capital structure consists of common stock, preferred stock, and debt.  Which of the following events would REDUCE its WACC?",
        "options": [
            "The market risk premium declines.",
            "The risk free increases.",
            "The company\u2019s beta increases.",
            "Expected inflation increases."
        ],
        "correct": 0,
        "explanation": "A decline in the market risk premium reduces the cost of equity (based on CAPM), which in turn lowers the firm's overall weighted average cost of capital (WACC)."
    },
    {
        "id": 19,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "You were hired as a consultant to Giambono Company, whose target capital structure is 40% debt, 15% preferred, and 45% common equity.  The after-tax cost of debt is 6.00%, the cost of preferred is 7.50%, and the cost of retained earnings is 12.75%.  The firm will not be issuing any new stock.  What is its WACC?",
        "options": [
            "8.98%",
            "9.26%",
            "9.54%",
            "9.83%"
        ],
        "correct": 1,
        "explanation": "WACC = (wd * kd) + (wp * kp) + (we * ks) = (0.40 * 6.00%) + (0.15 * 7.50%) + (0.45 * 12.75%) = 2.40% + 1.125% + 5.7375% = 9.2625% ≈ 9.26%."
    },
    {
        "id": 20,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "Flaherty Electric has a capital structure that consists of 70 percent equity and 30 percent debt.  The company\u2019s long-term bonds have a before-tax yield to maturity of 8.4 percent.  The company uses the DCF approach to determine the cost of equity.  Flaherty\u2019s common stock currently trades at $40.5 per share.  The year-end dividend (D1) is expected to be $2.50 per share, and the dividend is expected to grow forever at a constant rate of 7 percent a year.  The company estimates that it will have to issue new common stock to help fund this year\u2019s projects.  The company\u2019s tax rate is 40 percent.  What is the company\u2019s weighted average cost of capital, WACC?",
        "options": [
            "10.73%",
            "10.30%",
            "11.31%",
            "7.48%"
        ],
        "correct": 0,
        "explanation": "WACC = [0.3  0.084  (1 - 0.4)] + [0.7  ($2.5/($40.5) + 0.07)]\n     = 10.73%."
    },
    {
        "id": 21,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "Hamilton Company\u2019s 8 percent coupon rate, quarterly payment, $1,000 par value bond, which matures in 20 years, currently sells at a price of $686.86.  The company\u2019s tax rate is 40 percent.  What is the firm\u2019s component cost of debt for purposes of calculating the WACC?",
        "options": [
            "3.05%",
            "7.32%",
            "7.36%",
            "12.20%"
        ],
        "correct": 1,
        "explanation": "Financial calculator solution:\nCalculate the nominal YTM of bond:\nInputs:  N = 80; PV = -686.86; PMT = 20; FV = 1000.\nOutput:  I = 3.05% periodic rate.\nNominal annual rate = 3.05% \uf0b4 4 = 12.20%.\nCalculate kd after-tax:  kd,AT = 12.20(1 - T) = 12.20(1 - 0.4) = 7.32%."
    },
    {
        "id": 22,
        "chapter": 10,
        "topic": "Chapter 10 Concept",
        "question": "For a typical firm, which of the following is correct?  All rates are after taxes, and assume the firm operates at its target capital structure. Note. d is for debt; e is for equity",
        "options": [
            "rd > re >  WACC.",
            "re > rd > WACC.",
            "WACC > re > rd.",
            "re >  WACC > rd."
        ],
        "correct": 3,
        "explanation": "Equity is riskier than debt, so the cost of equity (re) is higher than the after-tax cost of debt (rd). Since the WACC is a weighted average of these component costs, it must fall between re and rd. Therefore, re > WACC > rd."
    },
    {
        "id": 23,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Which of the following statements is most correct?",
        "options": [
            "The NPV method assumes that cash flows will be reinvested at the cost of capital, while the IRR method assumes reinvestment at the IRR.",
            "The NPV method assumes that cash flows will be reinvested at the risk-free rate, while the IRR method assumes reinvestment at the IRR.",
            "The NPV method assumes that cash flows will be reinvested at the cost of capital, while the IRR method assumes reinvestment at the risk-free rate.",
            "The NPV method does not consider the inflation premium."
        ],
        "correct": 0,
        "explanation": "A key difference between the two methods is the reinvestment rate assumption: NPV assumes intermediate cash flows are reinvested at the firm's cost of capital, while IRR assumes they are reinvested at the IRR itself."
    },
    {
        "id": 24,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "A major disadvantage of the payback period is that it",
        "options": [
            "Is useless as a risk indicator.",
            "Ignores cash flows beyond the payback period.",
            "Does not directly account for the time value of money.",
            "Statements b and c are correct."
        ],
        "correct": 3,
        "explanation": "The payback period is flawed because it does not discount future cash flows (ignoring the time value of money) and completely ignores any cash flows that occur after the payback threshold is reached."
    },
    {
        "id": 25,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Which of the following statements is most correct?",
        "options": [
            "If a project\u2019s internal rate of return (IRR) exceeds the cost of capital, then the project\u2019s net present value (NPV) must be positive.",
            "If Project A has a higher IRR than Project B, then Project A must also have a higher NPV.",
            "The IRR calculation implicitly assumes that all cash flows are reinvested at a rate of return equal to the cost of capital.",
            "Statements a and c are correct."
        ],
        "correct": 0,
        "explanation": "Statement a is true; the other statements are false.  If the projects are mutually exclusive, then project B may have a higher NPV even though Project A has a higher IRR.  IRR is calculated assuming cash flows are reinvested at the IRR, not the cost of capital."
    },
    {
        "id": 26,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "The Seattle Corporation has been presented with an investment opportunity that will yield cash flows of $30,000 per year in Years 1 through 4, $35,000 per year in Years 5 through 9, and $40,000 in Year 10.  This investment will cost the firm $150,000 today, and the firm\u2019s cost of capital is 10 percent.  Assume cash flows occur evenly during the year, 1/365th each day.  What is the payback period for this investment?",
        "options": [
            "5.23 years",
            "4.86 years",
            "4.00 years",
            "6.12 years"
        ],
        "correct": 1,
        "explanation": "Using the even cash flow distribution assumption, the project will completely recover the initial investment after $30/$35 = 0.86 of Year 5:\nPayback = 4 +  = 4.86 years."
    },
    {
        "id": 27,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Coughlin Motors is considering a project with the following expected cash flows:\n\n\t\tProject\n\tYear          Cash Flow\t\n0\t-$700 million\n1\t200 million\n2\t370 million\n3\t225 million\n4\t700 million\n\nThe project\u2019s WACC is 10 percent.  What is the project\u2019s discounted payback?",
        "options": [
            "3.15 years",
            "4.09 years",
            "1.62 years",
            "3.09 years"
        ],
        "correct": 3,
        "explanation": "The PV of the outflows is -$700 million.  To find the discounted payback you need to keep adding cash flows until the cumulative PVs of the cash inflows equal the PV of the outflow:\n\n\t  Discounted\nYear\t  Cash Flow  \tCash Flow @ 10%\tCumulative PV\n  0\t-$700 million\t-$700.0000\t-$700.0000\n  1\t200 million\t181.8182\t-518.1818\n  2\t370 million\t305.7851\t-212.3967\n  3\t225 million\t169.0458\t-43.3509\n  4\t700 million\t478.1094\t434.7585\n\nThe payback occurs somewhere in Year 4.  To find out exactly where, we calculate $43.3509/$478.1094 = 0.0907 through the year.  Therefore, the discounted payback is 3.091 years."
    },
    {
        "id": 28,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "As the director of capital budgeting for Denver Corporation, you are evaluating two mutually exclusive projects with the following net cash flows:\n\n           \t\t    Project X  \t   Project Z\n                  Year     Cash Flow     Cash Flow\n                   0       -$100,000     -$100,000\n                   1          50,000        10,000\n                   2          40,000        30,000\n         \t      3          30,000         40,000\n                   4          10,000        60,000\n\nIf Denver\u2019s cost of capital is 15 percent, which project would you choose?",
        "options": [
            "Neither project.",
            "Project X, since it has the higher IRR.",
            "Project Z, since it has the higher NPV.",
            "Project X, since it has the higher NPV."
        ],
        "correct": 0,
        "explanation": "Numerical solution:\n\n\n\n\nFinancial calculator solution (in thousands):\nProject X:  Inputs:  CF0 = -100; CF1 = 50; CF2 = 40; CF3 = 30; \n                     CF4 = 10; I = 15.\n            Output:  NPVX = -0.833 = -$833.\n\nProject Z:  Inputs:  CF0 = -100; CF1 = 10; CF2 = 30; CF3 = 40; \n                     CF4 = 60; I = 15.\n            Output:  NPVZ = -8.014 = -$8,014.\n\nAt a cost of capital of 15%, both projects have negative NPVs and, thus, both would be rejected."
    },
    {
        "id": 29,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Your company is choosing between the following non-repeatable, equally risky, mutually exclusive projects with the cash flows shown below. Your cost of capital is 10 percent.  How much value will your firm sacrifice if it selects the project with the higher IRR?\n\nProject S:\t  0         1         2         3\n  |         |         |         |\n-1,000     500       500       500\n\nProject L:\t  0         1         2         3         4         5\n  |         |         |         |         |         |\n-2,000   668.76    668.76    668.76    668.76    668.76",
        "options": [
            "$243.43",
            "$291.70",
            "$332.50",
            "$481.15"
        ],
        "correct": 1,
        "explanation": "Project S:  Inputs:  CF0 = -1000; CF1 = 500; Nj = 3; I = 10.\n            Outputs:  $243.43; IRR = 23.38%.\n\nProject L:  Inputs:  CF0 = -2000; CF1 = 668.76; Nj = 5; I = 10.\n            Outputs:  $535.13; IRR = 20%.\n\nValue sacrificed:  $535.13 - $243.43 = $291.70."
    },
    {
        "id": 30,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Assume a project has normal cash flows.  All else equal, which of the following statements is CORRECT?",
        "options": [
            "The project\u2019s IRR increases as the WACC declines.",
            "The project\u2019s NPV increases as the WACC declines.",
            "The project\u2019s regular payback decreases as the WACC declines.",
            "The project\u2019s regular payback increases as the WACC declines."
        ],
        "correct": 1,
        "explanation": "Statement b is true, because a project\u2019s NPV increases as the WACC declines."
    },
    {
        "id": 31,
        "chapter": 11,
        "topic": "Chapter 11 Concept",
        "question": "Which of the following statements is CORRECT?",
        "options": [
            "One defect of the IRR method is that it does not take account of cash flows over a project\u2019s full life.",
            "One defect of the IRR method is that it does not take account of the time value of money.",
            "One defect of the IRR method is that it does consider the time value of money.",
            "One defect of the IRR method is that it assumes that the cash flows to be received from a project can be reinvested at the IRR itself, and that assumption is often not valid."
        ],
        "correct": 3,
        "explanation": "Questions similar with 31 above can be asked about the other three capital budgeting methods, NPV, payback period."
    },
]

# Helper: get questions filtered by chapter
def get_questions_by_chapter(chapter: int):
    return [q for q in QUESTIONS if q["chapter"] == chapter]

# Helper: get random subset
def get_random_questions(n: int = 10):
    import random
    return random.sample(QUESTIONS, min(n, len(QUESTIONS)))

CHAPTERS = {
    8: "Risk and Return",
    9: "Stock Valuation",
    10: "Cost of Capital",
    11: "Capital Budgeting",
}
