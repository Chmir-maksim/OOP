sequenceDiagram
    actor User
    participant OS as OrderService
    participant Repo as Repository
    participant PG as PaymentGateway
    participant N as Notifier

    User->>OS: place(order)
    OS->>Repo: save(order)
    Repo-->>OS: saved
    OS->>PG: charge(amount)

    alt Оплата успішна
        PG-->>OS: success
        OS->>N: send(order)
        N-->>OS: notification sent
        OS-->>User: Замовлення оформлено
    else Оплата відхилена
        PG-->>OS: rejected
        OS->>Repo: cancel(order)
        Repo-->>OS: cancelled
        OS-->>User: Помилка оплати
    end

