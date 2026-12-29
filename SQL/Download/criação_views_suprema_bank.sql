CREATE VIEW vw_total_contas_cliente AS
SELECT id_cliente, COUNT(*) AS total_contas
FROM contas
GROUP BY id_cliente;

CREATE VIEW vw_contas_detalhes AS
SELECT 
contas.numero_conta
,clientes.nome as nome_cliente
,agencias.nome as nome_agencia
,tipos_conta.nome as nome_tipo_conta
,status_conta.nome as nome_status_conta
,saldo_inicial
FROM contas
INNER JOIN clientes
ON contas.id_cliente = clientes.id_cliente
INNER JOIN agencias
ON contas.id_agencia = agencias.id_agencia
INNER JOIN tipos_conta
ON contas.id_tipo_conta = tipos_conta.id_tipo_conta
INNER JOIN status_conta
ON contas.id_status = status_conta.id_status;