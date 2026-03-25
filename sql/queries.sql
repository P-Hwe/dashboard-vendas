-- ──────────────────────────────────────────────
-- 1. Top 10 produtos mais vendidos (por quantidade)
-- ──────────────────────────────────────────────
SELECT
    p.nome,
    p.categoria,
    SUM(i.quantidade) AS total_vendido
FROM itens i
JOIN produtos p ON p.id = i.produto_id
JOIN pedidos  d ON d.id = i.pedido_id
WHERE d.status = 'concluído'
GROUP BY p.id
ORDER BY total_vendido DESC
LIMIT 10;

-- ──────────────────────────────────────────────
-- 2. Receita total por categoria
-- ──────────────────────────────────────────────
SELECT
    p.categoria,
    ROUND(SUM(i.quantidade * p.preco), 2) AS receita_total
FROM itens i
JOIN produtos p ON p.id = i.produto_id
JOIN pedidos  d ON d.id = i.pedido_id
WHERE d.status = 'concluído'
GROUP BY p.categoria
ORDER BY receita_total DESC;

-- ──────────────────────────────────────────────
-- 3. Faturamento mensal (evolução ao longo do tempo)
-- ──────────────────────────────────────────────
SELECT
    strftime('%Y-%m', d.data) AS mes,
    ROUND(SUM(i.quantidade * p.preco), 2) AS faturamento
FROM pedidos d
JOIN itens    i ON i.pedido_id  = d.id
JOIN produtos p ON p.id = i.produto_id
WHERE d.status = 'concluído'
GROUP BY mes
ORDER BY mes;

-- ──────────────────────────────────────────────
-- 4. Ticket médio por estado
-- ──────────────────────────────────────────────
SELECT
    c.estado,
    COUNT(DISTINCT d.id)                        AS total_pedidos,
    ROUND(SUM(i.quantidade * p.preco), 2)       AS receita,
    ROUND(SUM(i.quantidade * p.preco)
          / COUNT(DISTINCT d.id), 2)            AS ticket_medio
FROM pedidos  d
JOIN clientes c ON c.id = d.cliente_id
JOIN itens    i ON i.pedido_id  = d.id
JOIN produtos p ON p.id = i.produto_id
WHERE d.status = 'concluído'
GROUP BY c.estado
ORDER BY ticket_medio DESC;

-- ──────────────────────────────────────────────
-- 5. Clientes inativos há mais de 90 dias (risco de churn)
-- ──────────────────────────────────────────────
SELECT
    c.id,
    c.nome,
    c.email,
    MAX(d.data) AS ultima_compra,
    CAST(julianday('2024-12-31') - julianday(MAX(d.data)) AS INT) AS dias_inativo
FROM clientes c
JOIN pedidos d ON d.cliente_id = c.id
WHERE d.status = 'concluído'
GROUP BY c.id
HAVING dias_inativo > 90
ORDER BY dias_inativo DESC;

-- ──────────────────────────────────────────────
-- 6. Taxa de cancelamento por mês
-- ──────────────────────────────────────────────
SELECT
    strftime('%Y-%m', data) AS mes,
    COUNT(*) AS total_pedidos,
    SUM(CASE WHEN status = 'cancelado' THEN 1 ELSE 0 END) AS cancelados,
    ROUND(100.0 * SUM(CASE WHEN status = 'cancelado' THEN 1 ELSE 0 END)
          / COUNT(*), 1) AS taxa_cancelamento_pct
FROM pedidos
GROUP BY mes
ORDER BY mes;