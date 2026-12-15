def clean_email_list(emails):
    # Write your code below
    email=map(lambda x:x.strip().lower(),emails)
    def validity_email(email):
        if email.count('@')!=1:
            return False
        left,right=email.split('@')
        if left=='' or right=='':
            return  False
        return True
    valid_emails=filter(validity_email,email)  
    return list(valid_emails)