
import streamlit as st
import mysql.connector
import pandas as pd


def show_admin_dashboard():

    st.title("🌾 SmartKisan Admin Dashboard")
    st.caption("Manage users, crop predictions and platform activity")

    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
            host=st.secrets["MYSQL_HOST"],
            port=int(st.secrets["MYSQL_PORT"]),
            user=st.secrets["MYSQL_USER"],
            password=st.secrets["MYSQL_PASSWORD"],
            database=st.secrets["MYSQL_DATABASE"],
            connection_timeout=10
        )

        cursor = conn.cursor(dictionary=True)

        # Dashboard Metrics
        cursor.execute("SELECT COUNT(*) AS total FROM users")
        total_users = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM predictions")
        total_predictions = cursor.fetchone()["total"]

        cursor.execute(
            "SELECT COUNT(*) AS total FROM users WHERE role = 'admin'"
        )
        total_admins = cursor.fetchone()["total"]

        col1, col2, col3 = st.columns(3)

        col1.metric("👥 Total Users", total_users)
        col2.metric("🌱 Total Predictions", total_predictions)
        col3.metric("🛡️ Total Admins", total_admins)

        st.divider()

        # Recent Registrations
        st.subheader("👥 Recent Registrations")

        cursor.execute("""
            SELECT id, username, email, role, created_at
            FROM users
            ORDER BY id DESC
            LIMIT 10
        """)

        users = cursor.fetchall()
        users_df = pd.DataFrame(users)

        if not users_df.empty:
            st.dataframe(users_df, use_container_width=True)
        else:
            st.info("No users registered yet.")

        st.divider()

        # User Management
        st.subheader("⚙️ User Management")

        cursor.execute("""
            SELECT id, username, email, role, created_at
            FROM users
            ORDER BY id DESC
        """)

        all_users = cursor.fetchall()

        if all_users:
            st.dataframe(
                pd.DataFrame(all_users),
                use_container_width=True
            )

            normal_users = [
                user for user in all_users
                if user["role"] == "user"
            ]

            if normal_users:
                user_options = {
                    f'{user["username"]} ({user["email"]})': user["id"]
                    for user in normal_users
                }

                selected_user = st.selectbox(
                    "Select user to delete",
                    list(user_options.keys())
                )

                confirm_delete = st.checkbox(
                    "I confirm that I want to delete this user"
                )

                if st.button("🗑️ Delete User", type="primary"):
                    if confirm_delete:
                        cursor.execute(
                            "DELETE FROM users WHERE id = %s AND role = 'user'",
                            (user_options[selected_user],)
                        )
                        conn.commit()

                        st.success("User deleted successfully!")
                        st.rerun()
                    else:
                        st.warning("Please confirm before deleting.")

            else:
                st.info("No normal users available to delete.")

        else:
            st.info("No registered users found.")

        st.divider()

        
        
        # Premium Crop Analytics
        st.divider()
        st.subheader("🌾 SmartKisan Crop Analytics")

        cursor.execute("""
            SELECT
                predicted_crop,
                COUNT(*) AS total_predictions,
                COUNT(DISTINCT username) AS unique_users
            FROM predictions
            GROUP BY predicted_crop
            ORDER BY total_predictions DESC
        """)

        crops = cursor.fetchall()

        if crops:
            import matplotlib.pyplot as plt
            import numpy as np

            crop_df = pd.DataFrame(crops)

            x = np.arange(len(crop_df))
            width = 0.32

            fig, ax = plt.subplots(figsize=(11, 5))

            fig.patch.set_facecolor("#F5F9F5")
            ax.set_facecolor("#F5F9F5")

            bars1 = ax.bar(
                x - width / 2,
                crop_df["total_predictions"],
                width,
                label="Total Predictions",
                color="#16845B",
                edgecolor="white",
                linewidth=1.5
            )

            bars2 = ax.bar(
                x + width / 2,
                crop_df["unique_users"],
                width,
                label="Unique Users",
                color="#E5B84B",
                edgecolor="white",
                linewidth=1.5
            )

            ax.bar_label(bars1, padding=4, fontsize=10, fontweight="bold")
            ax.bar_label(bars2, padding=4, fontsize=10, fontweight="bold")

            ax.set_title(
                "Crop Recommendation Performance",
                fontsize=17,
                fontweight="bold",
                color="#164B36",
                pad=22
            )

            ax.set_xlabel(
                "Recommended Crops",
                fontsize=11,
                fontweight="bold"
            )

            ax.set_ylabel(
                "Number of Records",
                fontsize=11,
                fontweight="bold"
            )

            ax.set_xticks(x)
            ax.set_xticklabels(
                crop_df["predicted_crop"].str.title(),
                fontsize=10
            )

            ax.legend(
                loc="upper right",
                frameon=False,
                fontsize=10
            )

            ax.grid(axis="y", linestyle="--", alpha=0.2)
            ax.set_axisbelow(True)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.spines["left"].set_visible(False)

            ax.tick_params(left=False, bottom=False)

            ax.set_ylim(
                0,
                max(crop_df["total_predictions"].max(), 1) * 1.3
            )

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:
            st.info("No crop prediction data available.")


        # All Prediction Records
        st.subheader("📋 All Prediction Records")

        cursor.execute("""
            SELECT *
            FROM predictions
            ORDER BY id DESC
        """)

        predictions = cursor.fetchall()
        prediction_df = pd.DataFrame(predictions)

        if not prediction_df.empty:
            st.dataframe(prediction_df, use_container_width=True)

            csv = prediction_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download Prediction Report",
                data=csv,
                file_name="smartkisan_predictions.csv",
                mime="text/csv"
            )
        else:
            st.info("No prediction records available.")

    except Exception as e:
        st.error(f"Admin Dashboard Error: {e}")

    finally:
        if cursor:
            cursor.close()

        if conn and conn.is_connected():
            conn.close()
            
