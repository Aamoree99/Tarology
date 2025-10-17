// tests/user.integration.spec.js
import { describe, it, expect, beforeEach, afterEach } from "vitest";
import { UserAPI } from "../src/api/api";

describe("UserAPI — integration tests with localStorage", () => {
    const validUser = { username: "Admin", password: "Admin001" };

    beforeEach(() => localStorage.clear());
    afterEach(() => localStorage.clear());

    it("successful login stores token and returns correct user profile", async () => {
        const loginResponse = await UserAPI.login(validUser);

        expect(loginResponse).toHaveProperty("user");
        expect(loginResponse.user.username).toBe(validUser.username);
        expect(loginResponse).toHaveProperty("token");

        const storedToken = localStorage.getItem("sessionToken");
        expect(storedToken).toBe(loginResponse.token);

        const profile = await UserAPI.me();
        expect(profile.username).toBe(validUser.username);
    });

    it("login with invalid credentials throws error and does not store token", async () => {
        const invalidUser = { username: "Admin", password: "wrong" };

        await expect(UserAPI.login(invalidUser)).rejects.toThrow(/Invalid credentials/);
        expect(localStorage.getItem("sessionToken")).toBeNull();
    });

    it("logout clears token and makes subsequent requests unauthorized", async () => {
        await UserAPI.login(validUser);
        expect(localStorage.getItem("sessionToken")).not.toBeNull();

        await UserAPI.logout();
        expect(localStorage.getItem("sessionToken")).toBeNull();

        await expect(UserAPI.me()).rejects.toThrow(
            /credentials|401|Unauthorized|Forbidden|Учетные\sданные/i
        );
    });
});
