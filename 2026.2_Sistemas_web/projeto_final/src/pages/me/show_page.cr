class Me::ShowPage < MainLayout
  def content
    h1 "Seu perfil"
    used = StoredFileQuery.used_bytes(@current_user)

    ul class: "item-list" do
      li class: "item" do
        span "Nome: #{@current_user.name}", class: "item-name"
        link "Editar nome", to: Me::Edit
      end
      li "E-mail: #{@current_user.email}", class: "item"
      li class: "item quota", style: "flex-direction: column; align-items: stretch;" do
        span "#{used.humanize_bytes} usados de #{Storage::MAX_ACCOUNT_SIZE.humanize_bytes}"
        progress value: used.to_s, max: Storage::MAX_ACCOUNT_SIZE.to_s
      end
    end
  end
end
