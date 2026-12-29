DROP TRIGGER IF EXISTS
trg_transacoes_insert_saldo_atual;

CREATE TRIGGER trg_transacoes_insert_saldo_atual
AFTER INSERT ON transacoes
BEGIN
	UPDATE contas
	SET saldo_atual = saldo_inicial + (
	SELECT SUM (
  		CASE
  			WHEN tipo = 'CREDITO' THEN valor
    		when tipo = 'DEBITO' THEN -valor
    		ELSE 0
  		END
		)
	FROM transacoes
	WHERE id_conta = NEW.id_conta)
	WHERE id_conta = NEW.id_conta;
END;

DROP TRIGGER IF EXISTS
trg_transacoes_update_saldo_atual;

CREATE TRIGGER trg_transacoes_update_saldo_atual
AFTER UPDATE ON transacoes
BEGIN
	UPDATE contas
	SET saldo_atual = saldo_inicial + (
	SELECT SUM (
  	CASE
	  	WHEN tipo = 'CREDITO' THEN valor
	    when tipo = 'DEBITO' THEN -valor
	    ELSE 0
  	END
	)
	FROM transacoes
	WHERE id_conta = OLD.id_conta)
	WHERE id_conta = OLD.id_conta;

	UPDATE contas
	SET saldo_atual = saldo_inicial + (
	SELECT SUM (
  	CASE
	  	WHEN tipo = 'CREDITO' THEN valor
	    when tipo = 'DEBITO' THEN -valor
	    ELSE 0
  	END
	)
	FROM transacoes
	WHERE id_conta = NEW.id_conta)
	WHERE id_conta = NEW.id_conta;

END;


DROP TRIGGER IF EXISTS
trg_transacoes_delete_saldo_atual;

CREATE TRIGGER trg_transacoes_delete_saldo_atual
AFTER DELETE ON transacoes
BEGIN

	UPDATE contas
	SET saldo_atual = saldo_inicial + (
	SELECT SUM (
  	CASE
	  	WHEN tipo = 'CREDITO' THEN valor
	    when tipo = 'DEBITO' THEN -valor
	    ELSE 0
  	END
	)
	FROM transacoes
	WHERE id_conta = OLD.id_conta)
	WHERE id_conta = OLD.id_conta;

END;
