class Me::ShowPage < MainLayout
  def content
    h1 "Seu perfil"
    ul do
      li do
        span "Nome: #{@current_user.name}"
        link "Editar nome", to: Me::Edit
      end
      li "Email:  #{@current_user.email}"
      li "#{StoredFileQuery.used_bytes(@current_user).humanize_bytes} usados de #{Storage::MAX_ACCOUNT_SIZE.humanize_bytes}"
    end
  end
end
