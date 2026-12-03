class StoredFiles::Shares::IndexPage < MainLayout
  needs stored_file : StoredFile
  needs operation : CreateShare
  needs shares : ShareQuery

  def content
    link "Meus arquivos", to: Folders::Index, class: "back-link"
    h1 @stored_file.name
    div style: "margin-bottom: 1.5rem" do
      form_for StoredFiles::Shares::Create.with(@stored_file.id), class: "card" do
        mount Shared::Field, attribute: @operation.email, label_text: "E-mail", &.email_input
        submit "Compartilhar"
      end
    end
    render_shares
  end

  private def render_shares
    if @shares.none?
      para "Ainda não compartilhado com ninguém", class: "empty"
    else
      ul class: "item-list" do
        @shares.each do |share|
          li class: "item item-file" do
            span share.shared_with.email, class: "item-name"
            link "Remover", to: Delete.with(@stored_file.id, share.id), data_confirm: "Excluir o compartilhamento com: #{share.shared_with.email}?", class: "danger"
          end
        end
      end
    end
  end
end
