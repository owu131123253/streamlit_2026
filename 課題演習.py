import streamlit as st
import random

st.title("第8回 演習: 名探偵コナンおみくじアプリ")
st.caption("ボタンを押して、今日のあなたの「コナン運」とキャラクターからのメッセージを表示します！")

st.markdown("---")
st.subheader("演習: コナンおみくじ")
st.write("**課題**: 先生のおみくじアプリをベースに、名探偵コナンの世界観に変形したオリジナルアプリ。")

# 【ここを改造！】コナンおみくじデータの定義
# 運勢(fortune)をキャラクターや探偵ランクにし、メッセージや色をコナン風に変更しました。
omikuji_data = [
    {
        "fortune": "江戸川コナン（超大吉）",
        "message": "「真実はいつもひとつ！」今日のあなたは冴え渡っています。どんな難問も解決できるかも！",
        "image": "images/conan/conan.png",
        "color": "#1E90FF"  # コナンの青
    },
    {
        "fortune": "怪盗キッド（大吉）", 
        "message": "「また会おうぜ、名探偵…」華麗な一日になりそう！ラッキーアイテムはシルクハット🎩",
        "image": "images/conan/kid.png", 
        "color": "#FFFFFF"  # キッドの白
    },
    {
        "fortune": "服部平次（中吉）",
        "message": "「もろたで工藤！」親友や仲間と良い関係が築ける日。西の方角にツキがあるかも？",
        "image": "images/conan/heiji.png",
        "color": "#FF8C00"  # 平次の熱いオレンジ
    },
    {
        "fortune": "安室透（吉）",
        "message": "「僕の恋人は…この国さ」トリプルフェイスのように、いろんな場面で大活躍できる一日です！",
        "image": "images/conan/amuro.png",
        "color": "#F4A460"  # 安室さんのサンドベージュ
    },
    {
        "fortune": "灰原哀（末吉）",
        "message": "「焦っちゃだめ…時の流れに人は逆らえないもの」マイペースに落ち着いて過ごすのが吉よ。",
        "image": "images/conan/haibara.png",
        "color": "#DDA0DD"  # 灰原の紫・ラベンダー
    },
    {
        "fortune": "毛利小五郎（眠りの小吉）",
        "message": "「ガハハハ！」うっかりミスに注意。困ったときは、周りの優秀な人が助けてくれるかも？",
        "image": "images/conan/kogoro.png",
        "color": "#708090"  # 小五郎のスーツのグレー
    }
]

# おみくじを引くボタン
st.subheader("🏮 今日のコナン運を占ってみましょう")

if st.button("🎯 おみくじを引く", use_container_width=True):
    # ランダムに結果を選択
    result = random.choice(omikuji_data)
    
    # 結果表示 (先生の綺麗なHTMLデザインをそのまま活用！)
    st.markdown(f"""
    <div style="
        text-align: center;
        padding: 30px;
        border-radius: 15px;
        background-color: {result['color']};
        border: 3px solid #333;
        margin: 20px 0;
    ">
        <h1 style="
            font-size: 36px; /* 文字が長めなので少し小さくしました */
            margin: 0;
            color: #333;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        ">
            {result['fortune']}
        </h1>
    </div>
    """, unsafe_allow_html=True)
    
    # メッセージ表示
    st.info(f"💬 **キャラからのメッセージ**: {result['message']}")
    
    # 画像表示処理 (画像が無くても動く先生の親切設計をそのまま活用)
    try:
        st.image(result['image'], caption=f"{result['fortune']}のイメージ", width=300)
    except FileNotFoundError:
        st.warning(f"画像ファイル ({result['image']}) が見つかりません。")
        # コナンキャラに応じたemoji表示
        emoji_map = {
            "江戸川コナン（超大吉）": "🕵️‍♂️", 
            "怪盗キッド（大吉）": "🎩", 
            "服部平次（中吉）": "🏍️", 
            "安室透（吉）": "☕", 
            "灰原哀（末吉）": "🧪", 
            "毛利小五郎（眠りの小吉）": "💤"
        }
        st.markdown(f"<div style='text-align: center; font-size: 100px;'>{emoji_map.get(result['fortune'], '🔍')}</div>", unsafe_allow_html=True)
    except Exception as e:
        st.error(f"画像表示中にエラーが発生しました: {e}")
    
    # おまけの演出
    if "超大吉" in result['fortune'] or "怪盗キッド" in result['fortune']:
        st.balloons()
        st.success("🎉 素晴らしい運勢です！「真実はいつもひとつ！」")
    else:
        st.success("👍 今日も一日、事件に巻き込まれないように気をつけて過ごしましょう！")

else:
    st.write("上のボタンを押して、今日の運勢を占ってみてください！")

st.markdown("---")
st.success("✅ 名探偵コナンおみくじアプリにカスタマイズしました！")

# サイドバーの説明もコナン風に書き換え
st.sidebar.header("このアプリについて")
st.sidebar.success(
    """
    これは「おみくじアプリ」を名探偵コナン風にカスタマイズしたアプリです。
    - ボタンを押すと、コナンに登場するキャラクターがランダムで登場します。
    - 各キャラクターの名台詞やイメージカラーに合わせて画面が変化します。
    """
)
