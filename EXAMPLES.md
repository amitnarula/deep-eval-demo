# Example Conversation Flows

This document shows example conversations demonstrating the RAG-based banking agent in action.

## Example 1: Account Balance Query

```
User: "What's my account balance?"

System Analysis:
- Intent: account_balance
- RAG Documents Retrieved:
  1. account_types.txt (relevance: 0.82)
  2. customer_support.txt (relevance: 0.65)

Agent Response:
"I don't have access to your real account information as I'm an AI assistant, 
but I can explain how to check your balance:

1. **Online Banking**: Log into your account portal and your balance displays immediately
2. **Mobile App**: Open our banking app to see your current balance
3. **ATM**: Use any of our ATMs to check your balance
4. **Phone**: Call our customer service team at 1-800-555-2265
5. **Branch**: Visit any of our 500+ branch locations

Your balance updates in real-time across all channels. What account type do you have?"
```

## Example 2: Transfer Question

```
User: "How long does it take to transfer money to another bank?"

System Analysis:
- Intent: transfer
- RAG Documents Retrieved:
  1. transfers_payments.txt (relevance: 0.91)
  2. fees.txt (relevance: 0.68)

Agent Response:
"The time depends on the transfer method:

**ACH Transfers** (most common)
- Processing time: 1-3 business days
- Cost: FREE
- Best for: Standard transfers between accounts

**Wire Transfers**
- Processing time: Same-day to next business day
- Cost: $15 (domestic), $35-$50 (international)
- Best for: Urgent transfers

**Important Notes:**
- Transfers initiated after 5 PM EST will process the next business day
- Daily wire transfer limit: $10,000
- Daily ACH transfer limit: $50,000

For fastest transfers, wire transfers are your best option!"
```

## Example 3: Security Concern

```
User: "I'm worried about fraud. What protection do you offer?"

System Analysis:
- Intent: security
- RAG Documents Retrieved:
  1. security.txt (relevance: 0.96)

Agent Response:
"We take fraud protection very seriously! Here's what we provide:

**Zero Liability Protection**
- You're 100% protected against unauthorized transactions
- No liability for legitimate cardholders
- Report fraud within 30 days

**Our Defense Systems**
- Real-time fraud monitoring
- Machine learning anomaly detection
- Automatic account freezing if fraud detected
- Multi-factor authentication available

**Your Responsibilities**
- Never share your PIN, password, or SSN
- Verify URLs before logging in (phishing prevention)
- Use only secure networks for banking
- Monitor your accounts regularly

**If You Suspect Fraud:**
- Call our 24/7 Fraud Hotline: 1-800-555-FRAUD
- Change your password immediately
- Request a new debit/credit card

We'll cover 100% of any fraudulent activity. Trust us with your security!"
```

## Example 4: Fee Inquiry

```
User: "What fees do you charge for a checking account?"

System Analysis:
- Intent: fees
- RAG Documents Retrieved:
  1. fees.txt (relevance: 0.93)
  2. account_types.txt (relevance: 0.79)

Agent Response:
"Our checking account is affordable:

**Monthly Maintenance Fee**: $10
- Waived with direct deposit OR
- Waived with $1,500+ daily balance

**Transaction Fees**
- ATM withdrawal (out-of-network): $2.50
- ATM withdrawal (in-network): FREE
- Wire transfer (domestic): $15
- Check copies: $3 per check
- Overdraft fee: $35 per incident

**Ways to Avoid Fees:**
1. Set up direct deposit for your paycheck
2. Maintain $1,500+ daily balance
3. Use our ATM network (5,000+ nationwide)
4. Enable overdraft protection
5. Monitor your balance regularly

**Compare to Our Savings Account:**
- Monthly fee: $5 (waived with $2,500+ balance)
- Higher interest rates
- Limited to 6 withdrawals per month

Would you like to know about other account types?"
```

## Example 5: Multi-Turn Conversation

```
User: "What's the difference between checking and savings accounts?"

Agent: "Great question! Let me explain the key differences:

**Checking Account**
- Daily access to funds (debit card, checks, online transfers)
- Unlimited deposits and withdrawals
- Lower minimum balance ($100)
- Monthly fee: $10 (waivable)

**Savings Account**
- Designed for money storage and growth
- Limited to 6 withdrawals per month
- Higher interest rates (0.5-2.0% APY)
- Higher minimum balance ($500)
- Monthly fee: $5 (waivable with $2,500+ balance)

Most people use both - checking for daily expenses, savings for emergency fund!"

User: "What's the interest rate on savings?"

Agent: "Our savings accounts have tiered interest rates:

- **Standard Tier**: $500-$9,999 → 0.5% APY
- **Premium Tier**: $10,000-$49,999 → 1.25% APY  
- **Elite Tier**: $50,000+ → 2.0% APY

Higher balances earn more! Would you like to open a savings account?"

User: "How do I open an account?"

Agent: "You can open an account three ways:

1. **Online** (fastest): Visit www.bank.com/open - 5 minutes
2. **Mobile App**: Use our app to apply - 5 minutes
3. **In-Person**: Visit any of our 500+ branches

For online or mobile applications, you'll need:
- Valid government ID
- Social Security number
- Initial deposit ($100 for checking, $500 for savings)

All methods are secure and FDIC insured. Start here: www.bank.com/open"
```

## Example 6: General Inquiry with Multiple Sources

```
User: "Tell me about your services"

System Analysis:
- Intent: general
- RAG Documents Retrieved (no specific high-relevance match, using all):
  1. account_types.txt (relevance: 0.71)
  2. transfers_payments.txt (relevance: 0.68)
  3. customer_support.txt (relevance: 0.65)

Agent Response:
"Welcome! We offer comprehensive banking services:

**Account Types**
- Checking, Savings, Money Market, CD, Student accounts
- Interest rates up to 2% APY on savings
- FDIC insured up to $250,000

**Money Movement**
- Wire transfers (domestic & international)
- ACH transfers (free)
- Bill pay services
- Mobile payments
- 5,000+ ATMs nationwide

**Security**
- Zero fraud liability
- Multi-factor authentication
- 24/7 fraud monitoring
- FDIC insurance protection

**Customer Support**
- 500+ branch locations
- 24/7 phone support
- Live chat (Mon-Fri 9am-6pm)
- Online resources and tutorials

**No Fees for:**
- In-network ATM withdrawals
- ACH transfers
- Online banking access
- Mobile app

What would you like to learn more about?"
```

---

## RAG System In Action

Notice how the system:
1. ✅ Detects user intent accurately
2. ✅ Retrieves relevant documents automatically
3. ✅ Provides context-aware responses
4. ✅ Attributes sources for verification
5. ✅ Maintains conversational flow
6. ✅ Adapts tone to the query type

The RAG system enables the agent to provide **accurate, up-to-date information** without hallucinating banking details!
