const API_BASE = "http://127.0.0.1:8000/api";

async function request(path, options = {}) {
    const token = localStorage.getItem("sessionToken");

    const headers = {
        "Content-Type": "application/json",
        ...options.headers,
        ...(token ? { Authorization: `Token ${token}` } : {}),
    };

    let res, data;
    try {
        res = await fetch(`${API_BASE}${path}`, {
            ...options,
            headers,
        });

        data = await res.json();
    } catch (err) {
        throw new Error(err.message || "Network or parsing error");
    }

    if (res.status === 401 || res.status === 403) {
        localStorage.removeItem("sessionToken");
        const errorMsg = data?.detail || data?.message || data?.error || `HTTP ${res.status} ${res.statusText}`;
        throw new Error(errorMsg);
    }

    if (!res.ok) {
        const errorMsg = data?.detail || data?.message || data?.error || `HTTP ${res.status} ${res.statusText}`;
        throw new Error(errorMsg);
    }

    if (data.token) {
        localStorage.setItem("sessionToken", data.token);
    }

    return data;
}

// ----- Users API -----
export const UserAPI = {
    register: (payload) => request("/users/register/", { method: "POST", body: JSON.stringify(payload) }),
    login: (payload) => request("/users/login/", { method: "POST", body: JSON.stringify(payload) }),
    logout: () => request("/users/logout/", { method: "POST" }),
    me: () => request("/users/me/"),
    updateProfile: (payload) => request("/users/update_profile/", { method: "POST", body: JSON.stringify(payload) }),
    checkUnique: (payload) => request("/users/check_unique/", { method: "POST", body: JSON.stringify(payload) }),
    getPolicy: () => request("/users/policy/"),
    getTerms: () => request("/users/terms/"),
    getQuestionsHistory: (page = 1) => request(`/users/questions/history/?page=${page}`),
};

// ----- Tarot API -----
export const TarotAPI = {
    getTarologists: () => request("/tarot/tarologists/"),
    getTopics: () => request("/tarot/topics/"),
    createQuestion: (tarologistId, topicId, questionText) =>
        request("/tarot/questions/", {
            method: "POST",
            body: JSON.stringify({ tarologist: tarologistId, topic: topicId, question_text: questionText }),
        }),
    getQuestion: (qid) => request(`/tarot/questions/${qid}/`),
    getLatestQuestions: () => request("/tarot/questions/latest/"),
};
