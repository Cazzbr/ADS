class StoredFiles::Shares::IndexPage < MainLayout
  needs stored_file : StoredFile
  needs operation : CreateShare
  needs shares : ShareQuery

  def content
    link "Meus arquivos", to: Folders::Index
    h1 @stored_file.name
    form_for StoredFiles::Shares::Create.with(@stored_file.id) do
      mount Shared::Field, attribute: @operation.email, label_text: "E-mail", &.email_input
      submit "Compartilhar"
    end
    render_shares
  end

  private def render_shares
    if @shares.none?
      span "Ainda não compartilhado com ninguém"
    end
    ul do
      @shares.each do |share|
        li do
          span share.shared_with.email
          link "Remover", to: Delete.with(@stored_file.id, share.id), data_confirm: "Excluir o compartilhamento com: #{share.shared_with.email}?"
        end
      end
    end
  end
end
