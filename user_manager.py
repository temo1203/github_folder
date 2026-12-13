# py second.py
import asyncio

import httpx


async def manage_users():
    
    url = "https://6b1ef64b1cafc5cf6f0381c1.mockapi.io/todo"
    async with httpx.AsyncClient() as client:
        while True:
            try:
                choice = int(
                    input(
                        "1 - შექმნა | 2 - პაროლის შეცვლა | 3 - წაშლა | 4 - მომხმარებლების ნახვა | 5 - გამოსვლა: "
                    )
                )

                if choice == 1:
                    user = input("შეიყვანე მომხმარებელი: ").strip()
                    password = input("შეიყვანე პაროლი: ").strip()
                    if not user:
                        print("მომხმარებლის ველი ცარიელია")
                    elif len(user) < 4:
                        print("გთხოვთ 4-ზე მეტი სიმბოლო შეიყვანოთ")
                    elif user[0].isdigit():
                        print("პირველი სიმბოლო ციფრის ტოლი არ შეიძლება")
                    elif not password:
                        print("პაროლის ველი ცარიელია")
                    elif len(password) < 6:
                        print("გთხოვთ 6-ზე მეტი სიმბოლო შეიყვანოთ")
                    else:
                        res = await client.post(
                            url, json={"user": user, "password": password}
                        )
                        if res.status_code == 201:
                            print(
                                f"მონაცემი წარმატებულად დაემატა ბაზაში კოდით: {res.json()['id']}"
                            )
                        else:
                            print(f"დაფიქსირდა შეცდომა: {res.status_code}")
                elif choice == 2:
                    Id = int(input("შიყვანეთ უნიკალური კოდი: ").strip())
                    password = input("შეიყვანეთ ახალი პაროლი: ").strip()
                    if id == 0:
                        print("ესეთი Id არ არსებობს ")
                    elif type(Id) != int:
                        print("უნიკალურ კოდში მარტო ციფრებია")
                    elif not password:
                        print("პაროლის ველი ცარიელია")
                    elif len(password) < 6:
                        print("გთხოვთ 6-ზე მეტი სიმბოლო შეიყვანოთ")
                    else:
                        res = await client.patch(
                            f"{url}/{Id}", json={"password": password}
                        )
                        if res.status_code == 200:
                            print("პაროლი წარმატებულად შეიცვალა!")
                        elif res.status_code == 404:
                            print("ასეთი Id ბაზაში ვერ მოიზებნა!")
                        else:
                            print("დაფიქსირდა შეცდომა")
                elif choice == 3:
                    user_id = int(
                        input("შიყვანეთ უნიკალური კოდი რომლის წაშლაც გსურთ: ")
                    )
                    if user_id == 0:
                        print("ესეთი Id არ არსებობს ")
                    elif type(user_id) != int:
                        print("უნიკალურ კოდში მარტო ციფრებია")
                    else:
                        res = await client.delete(f"{url}/{user_id}")
                        if res.status_code == 200:
                            print("წარმატებით წაიშალა")
                        elif res.status_code == 404:
                            print("ესეთი Id ბაზაში ვერ მოიძებნა")
                        else:
                            print("დაფიქსირდა შეცდომა")
                elif choice == 4:
                    res = await client.get(url)
                    data = res.json()
                    print(data)
                elif choice == 5:
                    print("შენ დააჭირე გამოსვლას")
                    break
            except httpx.HTTPError as e:
                print(f"კავშირის ან HTTP მოთხოვნის შეცდომა: {e}")
            except httpx.TimeoutException:
                print("სერვერმა 5 წამში არ უპასუხა! შეამოწმე ინტერნეტი.")


asyncio.run(manage_users())
