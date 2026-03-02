<?php
require_once '../config/db.php';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Sanatização básica dos dados
    $instituicao = filter_input(INPUT_POST, 'instituicao', FILTER_SANITIZE_SPECIAL_CHARS);
    $responsavel = filter_input(INPUT_POST, 'responsavel', FILTER_SANITIZE_SPECIAL_CHARS);
    $email       = filter_input(INPUT_POST, 'email', FILTER_VALIDATE_EMAIL);
    $whatsapp    = filter_input(INPUT_POST, 'whatsapp', FILTER_SANITIZE_SPECIAL_CHARS);
    $demanda     = filter_input(INPUT_POST, 'demanda', FILTER_SANITIZE_SPECIAL_CHARS);

    if ($instituicao && $email) {
        try {
            $sql = "INSERT INTO faculdades (nome_instituicao, responsavel, email_corporativo, whatsapp, demanda) 
                    VALUES (:inst, :resp, :email, :wpp, :demanda)";
            
            $stmt = $pdo->prepare($sql);
            $stmt->execute([
                ':inst'    => $instituicao,
                ':resp'    => $responsavel,
                ':email'   => $email,
                ':wpp'     => $whatsapp,
                ':demanda' => $demanda
            ]);

            // Redireciona para uma página de sucesso
            header('Location: ../../public/obrigado.html');
            exit;

        } catch (PDOException $e) {
            die("Erro ao salvar lead: " . $e->getMessage());
        }
    } else {
        echo "Por favor, preencha todos os campos corretamente.";
    }
}