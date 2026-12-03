module Api::Auth::RequireAuthToken
  macro included
    before require_auth_token
  end

  private def require_auth_token
    if current_user?
      continue
    else
      json auth_error_json, 401
    end
  end

  private def auth_error_json
    ErrorSerializer.new(
      message: "Não autenticado.",
      details: auth_error_details
    )
  end

  private def auth_error_details : String
    if auth_token
      "O token de autenticação está incorreto."
    else
      "Um token de autenticação é necessário. Por favor inclua um token no parametro 'auth_token' ou cabeçalho de 'Authorization'."
    end
  end

  # Tells the compiler that the current_user is not nil since we have checked
  # that the user is signed in
  private def current_user : User
    current_user?.as(User)
  end
end
