START

CLASS Customer
    insert_card()
    enter_PIN()
    select_account()
    enter_amount()
END CLASS

CLASS ICICIBankServer
    validate_card_and_PIN()
    check_balance()
    deduct_amount()
END CLASS

CLASS CustomerAccount
    get_balance()
    update_balance()
END CLASS

CLASS CashDispenser
    dispense_cash()
END CLASS

CLASS ATM
    withdraw_money()

        CALL insert_card()
        CALL enter_PIN()
        CALL validate_card_and_PIN()

        IF credentials are valid THEN
            DISPLAY "Login Successful"

            DISPLAY "1. Savings Account"
            DISPLAY "2. Current Account"

            CALL select_account()
            CALL get_balance()
            DISPLAY "Available Balance"

            CALL enter_amount()
            CALL check_balance()

            IF balance is sufficient THEN
                CALL deduct_amount()
                CALL dispense_cash()
                DISPLAY "Transaction Successful"
            ELSE
                DISPLAY "Insufficient Balance"
            END IF

        ELSE
            DISPLAY "Invalid Card or PIN"
        END IF

    END
END CLASS

CREATE customer
CREATE bank
CREATE account
CREATE cash_dispenser
CREATE atm

CALL atm.withdraw_money()

STOP
