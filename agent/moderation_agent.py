# from data.users import USERS, BLOCK_THRESHOLD
# from data.platform_rules import PLATFORM_RULES
# from data.community_rules import COMMUNITY_RULES
# from agent.gemini import gemini_moderate


# class ModerationAgent:
#     async def run(self, user_id: str, community_id: str, content: str):
#         # STEP 1: User-status check (EARLY EXIT)
#         user = USERS.get(user_id, {"violations": 0, "blocked": False})

#         if user["blocked"]:
#             return {
#                 "decision": "BLOCKED",
#                 "reason": "User already blocked"
#             }

#         # STEP 2: Retrieve raw rules
#         platform_rules = PLATFORM_RULES
#         community_rules = COMMUNITY_RULES.get(community_id, "")

#         # STEP 3: Gemini makes decision
#         result = await gemini_moderate(
#             content,
#             platform_rules,
#             community_rules
#         )

#         # STEP 4: Enforcement
#         if result["decision"] == "REJECT":
#             user["violations"] += 1
#             if user["violations"] >= BLOCK_THRESHOLD:
#                 user["blocked"] = True
#                 result["decision"] = "BLOCKED"
#                 result["reason"] = "User blocked due to repeated violations"

#         USERS[user_id] = user
#         return result

# agent/moderation_agent.py

from data.users import USERS, BLOCK_THRESHOLD
from data.platform_rules import PLATFORM_RULES
from data.community_rules import COMMUNITY_RULES
from agent.gemini import gemini_moderate


class ModerationAgent:

    async def run(self, user_id: str, community_id: str, content: str):

        # STEP 1: Load user (or create new)
        user = USERS.get(
            user_id,
            {"violations": 0, "blocked": False}
        )

        # STEP 2: Early exit if user is already blocked
        if user["blocked"]:
            return {
                "decision": "BLOCKED",
                "reason": "User is already blocked due to past violations"
            }

        # STEP 3: Retrieve rules
        platform_rules = PLATFORM_RULES
        community_rules = COMMUNITY_RULES.get(community_id, "")

        # STEP 4: Send content + rules to Gemini
        gemini_result = await gemini_moderate(
            content,
            platform_rules,
            community_rules
        )

        # STEP 5: Enforcement (this is the key part)
        if gemini_result["decision"] == "REJECT":
            # ✅ increment violation count
            user["violations"] += 1

            # Block user if threshold reached
            if user["violations"] >= BLOCK_THRESHOLD:
                user["blocked"] = True
                gemini_result["decision"] = "BLOCKED"
                gemini_result["reason"] = (
                    "User blocked due to repeated policy violations"
                )

        # STEP 6: Save updated user back to USERS
        USERS[user_id] = user

        # STEP 7: Return final decision
        return gemini_result
