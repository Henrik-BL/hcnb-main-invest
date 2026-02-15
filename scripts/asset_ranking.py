from src.ranking_service import RankingService

ranking_service = RankingService()


print("Getting data ...")

result_list = ranking_service.get_ranking()


for item in result_list:
    print(f"{item.ticker} - {item.ranking_points} latest report {item.stock_data.last_quarter_date}")
    for item_count in item.compare_values_winning_count:
        print(f"{item_count}")

print("")