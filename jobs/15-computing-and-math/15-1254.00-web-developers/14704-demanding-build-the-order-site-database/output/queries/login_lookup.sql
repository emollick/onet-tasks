SELECT login_id, email, password_hash, login_state, mail_ok
FROM login
WHERE email = lower(trim(:email));
