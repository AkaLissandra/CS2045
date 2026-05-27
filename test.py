def process_loan(age, income, credit_score, employment):
    # 1. Ràng buộc dữ liệu
    if not isinstance(age, int) or age < 18 or age > 65:
        return "Invalid Input"
        
    if not isinstance(income, (float, int)) or income < 5.0 or income > 500.0:
        return "Invalid Input"
        
    if not isinstance(credit_score, int) or credit_score < 300 or credit_score > 850:
        return "Invalid Input"
        
    if employment not in ["C", "F"]:
        return "Invalid Input"

    # 2. Phân loại Rủi ro
    if 300 <= credit_score <= 500:
        risk = "High"
    elif 501 <= credit_score <= 700:
        risk = "Medium"
    else:  # 701 - 850
        risk = "Low"

    # 3. Logic Nghiệp vụ
    if risk == "High":
        return "REJECT"

    if income < 15.0:
        if employment == "F" or risk == "Medium":
            return "REJECT"
        if risk == "Low" and employment == "C":
            return "MANUAL REVIEW"
            
    else:  # income >= 15.0
        if risk in ["Medium", "Low"]:
            if employment == "C":
                return "APPROVE"
            else:
                return "MANUAL REVIEW"

# ==========================================
# TEST RUNNER & VERIFICATION
# ==========================================
test_cases = [
    # (TC_ID, age, income, credit_score, employment, Expected_Output)
    ("TC01", 17, 20.0, 600, "C", "Invalid Input"),
    ("TC02", 66, 20.0, 600, "C", "Invalid Input"),
    ("TC03", 30, 4.9, 600, "C", "Invalid Input"),
    ("TC04", 30, 500.1, 600, "C", "Invalid Input"),
    ("TC05", 30, 20.0, 299, "C", "Invalid Input"),
    ("TC06", 30, 20.0, 851, "C", "Invalid Input"),
    ("TC07", 30, 20.0, 600, "X", "Invalid Input"),
    ("TC08", 18, 10.0, 300, "C", "REJECT"),
    ("TC09", 65, 100.0, 500, "F", "REJECT"),
    ("TC10", 30, 5.0, 501, "C", "REJECT"),
    ("TC11", 30, 14.9, 700, "F", "REJECT"),
    ("TC12", 40, 10.0, 701, "F", "REJECT"),
    ("TC13", 40, 14.8, 850, "C", "MANUAL REVIEW"),
    ("TC14", 35, 15.0, 600, "C", "APPROVE"),
    ("TC15", 40, 500.0, 750, "C", "APPROVE"),
    ("TC16", 50, 15.1, 699, "F", "MANUAL REVIEW"),
    ("TC17", 30, 499.9, 849, "F", "MANUAL REVIEW")
]

def run_tests():
    passed = 0
    print(f"{'TC ID':<6} | {'Status':<6} | {'Actual Output'}")
    print("-" * 35)
    
    for tc_id, age, inc, score, emp, expected in test_cases:
        actual = process_loan(age, inc, score, emp)
        if actual == expected:
            passed += 1
            print(f"{tc_id:<6} | PASSED | {actual}")
        else:
            print(f"{tc_id:<6} | FAILED | Expected: {expected}, Got: {actual}")
            
    print("-" * 35)
    print(f"Total Tests: {len(test_cases)}")
    print(f"Passed     : {passed}/{len(test_cases)}")
    if passed == len(test_cases):
        print("=> SUCCESS: Code chứng minh đã passed 100% test cases!")

# Thực thi kiểm thử
run_tests()