import pyxel
import random

#移動速度
PLAYER_SPEED = 2
ENEMY_SPEED = 2

#出現敵数
MAX_ENEMIES = 3  # 最大3体まで

#タイトル
stage_num = 0

#ボタン選択用変数
now_bottom = 0

#操作方法の画面を見ているか
bool_controll = False
#オプション画面を見ているか
bool_option = False

#音の大きさをオプションで変更可能にする
sound_num = 3
music_num = 3

# 衝突フラグと表示タイマーを追加
is_colliding = False  # 衝突中かどうかを判定
collision_timer = 0   # 衝突後のイラスト表示時間

def __init__():
    pyxel.init(128, 180)
    pyxel.load("my_resource.pyxres") 
    reset()
    sound()
    pyxel.run(update, draw)

def sound():
    global sound_num
    #ボタン選択音
    pyxel.sound(0).set("e3a3","t",str(sound_num),"n", 10)
    #ボタン
    pyxel.sound(1).set("a3b3","s",str(sound_num),"f", 10)
    #戻るボタン
    pyxel.sound(2).set("b3a3","s",str(sound_num),"f", 10)


def reset():
    global player_x, player_y, player_vy, gravity
    global scroll_x, enemy_x, enemy_y, enemy_speed, health, game_over
    global apple_x, apple_y, floor_timer, frame_count, score, enemy_count
    global is_jumping, jump_charge,bool_jump_charge
    global ground,bool_ground
    global stage_num,game_clear
    global slime_direct

    player_x = 70
    player_y = 150
    
    #ジャンプ溜め
    jump_charge = 0
    bool_jump_charge = False

    #スタート直後で無ければステージ数初期化
    if(stage_num != 0):
        stage_num = 1

    #地面の判定
    ground = pyxel.height - 32
    bool_ground = True

    #移動床
    # move_floor1 = 60
    # move_floor2 = 76
    # move_left = True

    #垂直方向（上下方向）の速度を0
    player_vy = 0
    #落ちる時の速さをゆっくり
    gravity = 0.5
    
    #得点
    score = 0
    
    #ジャンプフラグ
    is_jumping = False

    scroll_x = 0
    enemy_speed = 2
    
    health = 100    #体力
    game_over = False   #ジャンプフラグ
    game_clear = False

    #敵のx座標は固定して、リストにて格納
    enemy_x = [160]
    #敵のy座標は変動して、リストに格納
    enemy_y = [random.randint(10, 170)]
   
    enemy_count = 1

    apple_x = 60
    apple_y = 20
    
    #  床の出現タイマー（初期値０）
    floor_timer = 0

    #時間経過を考える
    frame_count = 0    

    #スタート時のキャラクターの向き
    slime_direct = "right"

def update():
    global frame_count, game_over, health, enemy_count, scroll_x, game_over
    global collision_timer, is_colliding,stage_num
    global enemy_y
    
    # ゲーム進行中の処理
    if collision_timer > 0:
        collision_timer -= 1
    else:
        is_colliding = False  # 衝突中でない状態に戻す

    #タイトル画面でボタン実装
    if(stage_num == 0):
        update_bottom()

    #y座標ランダム
    # if(stage_num ==1):
    #     enemy_y = [random.randint(10, 90)]
    # elif(stage_num ==2):
    #    enemy_y = [random.randint(40, 180)]


    if  game_over :  # ゲームオーバーまたは死亡時の処理
        update_dead_player()  # 昇天するプレイヤーの処理
        if pyxel.btn(pyxel.KEY_A):  # スペースキーでリセット
            reset()
        return
    #クリア時の処理
    if game_clear:
        stage_num = 3
        #Aキーでタイトルに戻る
        if pyxel.btn(pyxel.KEY_A):
            stage_num = 0
            reset()
        return
    # ゲーム進行中の処理
    frame_count += 1
    scroll_x += 1

    # 各アップデート関数の呼び出し
    update_player()
    update_enemy()
    check_collision()
    sound()

    # HPが0になったらゲームオーバー状態に移行
    if health <= 0:
        game_over = True
       
        
#敵の追加処理


def update_player():
    global player_x, player_y, player_vy, gravity, is_jumping,jump_charge,bool_jump_charge
    global ground,bool_ground,stage_num

    #キー操作
    if pyxel.btn(pyxel.KEY_LEFT):
        player_x -= PLAYER_SPEED
    if pyxel.btn(pyxel.KEY_RIGHT):
        player_x += PLAYER_SPEED

    #SPACEキーでジャンプ
    if pyxel.btn(pyxel.KEY_SPACE) and player_y > 0:
        #ジャンプ溜め
        bool_jump_charge = True
        if(jump_charge > 7):
            jump_charge = 7
        else:
            #音を鳴らす
            pyxel.play(0,0,True)
            jump_charge += 0.5
    else:
        #SPACEを離した瞬間に飛ぶand (is_jumping == False)
        if((bool_jump_charge == True)):
                player_vy = -jump_charge
                jump_charge = 0
                bool_jump_charge =False
    #ジャンプ一回のみ
    if(player_y != ground):
      bool_jump_charge = False

    # if(bool_ground):
    #     #ブロックの上に乗っていない時は地面に立つ

    if(stage_num == 1):
        #ブロックの当たり判定を追加
        if (player_x > 0 and player_x < 48) and (player_y >=120 and player_y < 140):
                #ブロックの上に乗る
            if(player_y == 120):
                bool_ground = True
               
            elif(player_vy < 0):
            #     bool_ground = True
                 player_y = 140
                 player_vy += gravity
            else:
                #bool_ground = False
                ground = 120
                player_vy = 0

        elif(player_x > 80 and player_x < 112) and (player_y >=80 and player_y < 100):
                #ブロックの上に乗る
            if(player_y == 80):
                bool_ground = False
            elif(player_vy < 0):
                bool_ground = True
                player_y = 100 
                player_vy += gravity
            else:
                bool_ground = False
                player_y = 80
                ground = 80
                player_vy = 0
        elif(player_x > 48 and player_x < 80) and (player_y >=40 and player_y < 60):
                #ブロックの上に乗る
            if(player_y == 40):
                bool_ground = False
            elif(player_vy < 0):
                bool_ground = True
                player_y = 60
                player_vy += gravity
            else:
                bool_ground = False
                player_y = 40
                ground = 40
                player_vy = 0

        else:
            #カービーの垂直方向は、重力値を加算
            player_vy += gravity

            ground = pyxel.height - 32
    
    if(stage_num == 2):
    #     #移動床の設定
    #     if(move_left):
    #         move_floor1 -= 1
    #         move_floor2 -= 1
    #     else:
    #         move_floor1 += 1
    #         move_floor2 += 1
        
    #     if(move_floor1 < 40):
    #         move_left = False
    #         move_floor1 += 1
    #         move_floor2 += 1
    #     elif(move_floor2 > 92):
    #         move_left = True
    #         move_floor1 -= 1
    #         move_floor2 -= 1

        #ブロックの当たり判定を追加
        if (player_x > 0 and player_x < 40) and (player_y >=140 and player_y < 160):
                #ブロックの上に乗る
            if(player_y == 140):
                bool_ground = False
                # player_vy = 0
            elif(player_vy < 0):
                bool_ground = True
                player_y = 160
                player_vy += gravity
            else:
                bool_ground = False
                player_y = 140
                ground = 140
                player_vy = 0
        elif (player_x > 80 and player_x < 96) and (player_y >=90 and player_y < 110):
                #ブロックの上に乗る
            if(player_y == 90):
                bool_ground = False
                # player_vy = 0
            elif(player_vy < 0):
                bool_ground = True
                player_y = 110
                player_vy += gravity
            else:
                bool_ground = False
                player_y = 90
                ground = 90
                player_vy = 0
        else:
            #カービーの垂直方向は、重力値を加算
            player_vy += gravity

            ground = pyxel.height
    
    #カービーの垂直方向は、重力値を加算
    # player_vy += gravity

    #カービーのy座標を更新
    player_y += player_vy

    #y座標の制限
    if player_y < 0:
        if(stage_num == 1):
            player_y = pyxel.height -32
            update_stage()
    if player_y > ground:
        if(stage_num == 1):
            player_y = ground
        if(stage_num == 2):
            player_y =ground
            if(player_y > pyxel.height-16):
                player_y = 0
                bool_ground = True
                stage_num = 1           

    #x座標の制限
    if player_x < 0:
        player_x = 0
    if player_x > pyxel.width - 16:
        player_x = pyxel.width - 16

    

    #カービーがジャンプ中であるかどうかを判定
    #player_vyが負（上昇中）のときにTrueを返し、そうでなければFalse
    is_jumping = (player_vy < 0)

#死んだプレイヤーの関数を追加、昇天させる
def update_dead_player():
    global player_y
    player_y = player_y 
    #ずっと昇天し続けると処理に負荷がかかるのでif文で止める
    if player_y < -16:
        player_y = -16
# 二面に行く
def update_stage():
    global stage_num

    if(stage_num == 0):
        #ステージ数初期化
        stage_num = 1
    elif stage_num == 1:
        #ステージ数
        stage_num = 2


#敵の出現更新
def update_enemy():
    global enemy_x, enemy_y, enemy_speed
    for i in range(len(enemy_x)):

        #ここにenemy_xの処理を書くとナナメに動ける

        enemy_x[i] -= enemy_speed
        #画面左端に来た時の出現更新
        if enemy_x[i] < -16:
            enemy_x[i] = pyxel.width
            if(stage_num ==1):
                enemy_y[i] = random.randint(0, 138)
            elif stage_num ==2:
                enemy_y[i] = random.randint(36, 164)




def check_collision():
    global player_x, player_y, enemy_x, enemy_y, health, apple_x, apple_y, score
    global is_colliding, collision_timer
    global game_clear

    player_right = player_x + 16
    player_bottom = player_y + 16

    if not stage_num ==0:
        for i in range(len(enemy_x)):
            #出現した敵の右端と底を定義
            enemy_right = enemy_x[i] + 16
            enemy_bottom = enemy_y[i] + 16

            #衝突を定義
            collision = (player_right > enemy_x[i] and
                        player_x < enemy_right and
                        player_bottom > enemy_y[i] and
                        player_y < enemy_bottom)

            if collision:
                #敵の上部衝突
                top_collision = (player_bottom <= enemy_y[i] + 8)
                #敵の下部衝突
                # bottom_collision = (collision and player_bottom >= enemy_bottom - 8 and player_y < enemy_bottom)

                bottom_collision = (player_y >= enemy_bottom - 8)
                #敵の左端衝突
                left_collision = (player_right <= enemy_x[i] + 8)
                #敵の右端衝突
                right_collision = (player_x >= enemy_right - 8)

                # #敵の頭部で衝突
                # if top_collision:
                #     score += 10
                
                # #頭部以外の敵衝突
                # el
                if left_collision or right_collision or bottom_collision or top_collision:
                    #衝突中のフラグを立てる
                    is_colliding = True
                    # 衝突後のイラスト表示時間（15frame / 30fps = 0.5秒）
                    collision_timer = 15  
                    
                    # i == 0 → 1体目の敵: -10HP
                    # i == 1 → 2体目の敵: -20HP
                    # i >= 2 → 3体目の敵: -30HP
                    if i == 0:
                        health -= 10
                    elif i ==1:
                        health -= 20
                    else:
                        health -=30
                    
                    # HPが0未満にならないようにする
                    if health < 0:
                        health = 0
            
                enemy_y[i] = -16

    #りんごの衝突HP回復
    if (player_right > apple_x and player_x < apple_x + 16 and
        player_bottom > apple_y and player_y < apple_y + 16):
        if stage_num == 2:
            game_clear = True
                

def draw():
    pyxel.cls(7)
    if(stage_num == 0):
        draw_start()
        draw_ui_bottom()
        #draw_controll()
    else:
        draw_bg()
        draw_player()
        draw_enemy()
        draw_apple()
        draw_ui()
#スタート画面を描写
def draw_start():
    pyxel.blt(0, 0, 1, 0, 0, 160, 240)

        
#矢印を動かす
def draw_arrow():
    if((frame_count % 32 >= 0 and frame_count % 32 <= 4) or
     (frame_count % 32 >=29 and frame_count % 32 <= 31)):
            pyxel.blt(110, 140, 0, 32, 0, 8, 8, 0)
    elif((frame_count % 32 >= 5 and frame_count % 32 <= 8) or
     (frame_count % 32 >=25 and frame_count % 32 <= 28)):

            pyxel.blt(110, 140, 0, 40, 0, 8, 8, 0)
    elif((frame_count % 32 >= 9 and frame_count % 32 <= 12) or
     (frame_count % 32 >=21 and frame_count % 32 <= 24)):
            pyxel.blt(110, 140, 0, 32, 8, 8, 8, 0)
    elif((frame_count % 32 >= 13 and frame_count % 32 <= 16) or
     (frame_count % 32 >=17 and frame_count % 32 <= 20)):
            pyxel.blt(110, 140, 0, 40, 8, 8, 8, 0)
    

#背景(山と雲)を固定表示、地面はスクロール表示
def draw_bg():
    global scroll_x
    if stage_num == 1:
        pyxel.blt(0, 0, 0, 0, 48, 160, 240,2)
    elif stage_num == 2:
        pyxel.blt(0, 0, 0, 0, 16, 160, 240,2)
    


    #地面タイルを画面全体に描画
    # for x in range(0, 160 + 16, 16):
    #     # タイル画像をスクロールに応じて配置
    #     pyxel.blt(x-16, 104, 0, 0, 32, 16, 16, 7)
    #ステージ毎にブロックを表示
    if(stage_num == 1):
        for x in range(2):
            pyxel.blt(16*(x+1),136,0,128,29,16,2,7)
        for x in range(1):
            pyxel.blt(80+16*(x+1),96,0,128,29,16,2,7)
        for x in range(2):
            pyxel.blt(42+16*(x+1),56,0,128,29,16,2,7)
    elif(stage_num == 2):
        for x in range(2):
            pyxel.blt(16*(x+1),156,0,128,29,16,2,7)
        for x in range(1):
            pyxel.blt(70+16*(x+1),106,0,128,29,16,2,7)
        
    

def draw_player():
    global player_x, player_y, game_over, is_jumping
    global slime_direct
    
    if not (game_over or game_clear):
        if is_colliding:  # 衝突中のイラスト
            pyxel.blt(player_x, player_y, 0, 80, 0, 16, 16, 13)
        else:
            
            # ジャンプ中の描写
            if is_jumping:
                if pyxel.btn(pyxel.KEY_LEFT):  # 左キー押下時のジャンプ
                    pyxel.blt(player_x, player_y, 0, 96, 0, 16, 16, 13)
                elif pyxel.btn(pyxel.KEY_RIGHT):  # 右キー押下時のジャンプ
                    pyxel.blt(player_x, player_y, 0, 0, 0, 16, 16, 13)
                else:  # ジャンプ中で左右キーが押されていない場合
                    if pyxel.btn(pyxel.KEY_RIGHT):
                        pyxel.blt(player_x, player_y, 0, 0, 0, 16, 16, 13)
                    elif pyxel.btn(pyxel.KEY_LEFT):
                        pyxel.blt(player_x, player_y, 0, 96, 0, 16, 16, 13)
                    elif slime_direct == "left":
                        pyxel.blt(player_x, player_y, 0, 96, 0, 16, 16, 13)
                    elif slime_direct == "right":
                        pyxel.blt(player_x, player_y, 0, 0, 0, 16, 16, 13)
            else:
                #ジャンプ溜め中の描写
                if pyxel.btn(pyxel.KEY_SPACE):
                    if pyxel.btn(pyxel.KEY_LEFT):
                        pyxel.blt(player_x, player_y, 0, 112, 0, 16, 16, 13)
                    elif pyxel.btn(pyxel.KEY_RIGHT):
                        pyxel.blt(player_x, player_y, 0, 128, 0, 16, 16, 13)
                    else:
                        if slime_direct == "left":
                            pyxel.blt(player_x, player_y, 0, 112, 0, 16, 16, 13)
                        elif slime_direct == "right":
                            pyxel.blt(player_x, player_y, 0, 128, 0, 16, 16, 13)
                else:
                    # 平常時の描写
                    if pyxel.btn(pyxel.KEY_LEFT):  # 左キー押下時の平常時
                        slime_direct = "left"
                        pyxel.blt(player_x, player_y, 0, 64, 0, 16, 16, 13)
                    elif pyxel.btn(pyxel.KEY_RIGHT):  # 右キー押下時の平常時
                        slime_direct = "right"
                        pyxel.blt(player_x, player_y, 0, 48, 0, 16, 16, 13)
                    else:  # 平常時で左右キーが押されていない場合
                        if(slime_direct == "right"):
                            #HP50以上の待機モーション
                            if(health >= 50):
                                if(frame_count % 64 >= 0 and frame_count % 64 <= 31):
                                        pyxel.blt(player_x, player_y, 0, 48, 0, 16, 16, 13)
                                elif(frame_count % 64 >= 32 and frame_count % 64 <= 63):
                                        pyxel.blt(player_x, player_y, 0, 160, 0, 16, 16, 13)
                            else:
                                #HP50未満でしんどそうにする
                                if((frame_count % 64 >= 0 and frame_count % 64 <= 8) or
                                (frame_count % 64 >=57 and frame_count % 64 <= 63)):
                                        pyxel.blt(player_x, player_y, 0, 48, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 9 and frame_count % 64 <= 16) or
                                (frame_count % 64 >=49 and frame_count % 64 <= 56)):
                                        pyxel.blt(player_x, player_y, 0, 160, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 17 and frame_count % 64 <= 24) or
                                (frame_count % 64 >=41 and frame_count % 64 <= 48)):
                                        pyxel.blt(player_x, player_y, 0, 192, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 25 and frame_count % 64 <= 32) or
                                (frame_count % 64 >=33 and frame_count % 64 <= 40)):
                                        pyxel.blt(player_x, player_y, 0, 224, 0, 16, 16, 13)
                                
                        elif(slime_direct == "left"):
                            if(health >= 50):
                                if(frame_count % 64 >= 0 and frame_count % 64 <= 31):
                                        pyxel.blt(player_x, player_y, 0, 64, 0, 16, 16, 13)
                                elif(frame_count % 64 >= 32 and frame_count % 64 <= 63):
                                        pyxel.blt(player_x, player_y, 0, 176, 0, 16, 16, 13)
                            else:
                                #ちょっと上下する
                                if((frame_count % 64 >= 0 and frame_count % 64 <= 8) or
                                (frame_count % 64 >=57 and frame_count % 64 <= 63)):
                                        pyxel.blt(player_x, player_y, 0, 64, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 9 and frame_count % 64 <= 16) or
                                (frame_count % 64 >=49 and frame_count % 64 <= 56)):
                                        pyxel.blt(player_x, player_y, 0, 176, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 17 and frame_count % 64 <= 24) or
                                (frame_count % 64 >=41 and frame_count % 64 <= 48)):
                                        pyxel.blt(player_x, player_y, 0, 208, 0, 16, 16, 13)
                                elif((frame_count % 64 >= 25 and frame_count % 64 <= 32) or
                                (frame_count % 64 >=33 and frame_count % 64 <= 40)):
                                        pyxel.blt(player_x, player_y, 0, 240, 0, 16, 16, 13)
    
    # ゲームオーバー時の描写
    elif(game_over):
        pyxel.text(60, 50, "GAME OVER", pyxel.COLOR_RED)
        pyxel.text(50, 60, "Press A to Reset", pyxel.COLOR_RED)
        pyxel.blt(player_x, player_y, 0, 80, 0, 16, 16, 13)
    #ゲームクリア
    else:
        pyxel.blt(0, 0, 2, 0, 0, 160, 240)


#敵の描写（3体分）
def draw_enemy():
    global enemy_x, enemy_y
    if not stage_num == 3:
        for i in range(len(enemy_x)):
            if enemy_y[i] > 0:
                if i == 0:
                    # 1体目の敵
                    if frame_count % 6 == 0 or frame_count % 6 == 1:
                        pyxel.blt(enemy_x[i], enemy_y[i], 0, 16, 0, 16, 16, 13)
                    elif frame_count % 6 == 2 or frame_count % 6 == 3:
                        pyxel.blt(enemy_x[i], enemy_y[i], 0, 160, 16, 16, 16, 13)
                    elif(frame_count % 6 == 4) or frame_count % 6 == 5 :
                        pyxel.blt(enemy_x[i], enemy_y[i], 0, 176, 16, 16, 16, 13)
                # elif i == 1:
                #     # 2体目の敵
                #     pyxel.blt(enemy_x[i], enemy_y[i], 0, 16, 16, 16, 16, 13)
                # else:
                #     # 3体目の敵
                #     pyxel.blt(enemy_x[i], enemy_y[i], 0, 32, 0, 16, 16, 13)

#りんごの描写
def draw_apple():
    if stage_num == 2:
        pyxel.blt(60, 20, 0, 144, 0, 16, 16, 0)

def update_bottom():    
    global now_bottom
    if not bool_controll == True and not bool_option == True:
        if(pyxel.btnp(pyxel.KEY_DOWN)):
            
            #選択の呼び出し
            if(now_bottom == 0):
                now_bottom = 1
                pyxel.play(0,0,False)
            #下↓を押すと下の項目が選択される
            elif(now_bottom == 1):
                now_bottom = 2
                pyxel.play(0,0,False)
            elif(now_bottom == 2):
                now_bottom = 3
                pyxel.play(0,0,False)
        elif(pyxel.btnp(pyxel.KEY_UP)):
            if(now_bottom == 3):
                pyxel.play(0,0,False)
                now_bottom = 2
            elif(now_bottom == 2):
                now_bottom = 1
                pyxel.play(0,0,False)
def update_bgm():
    global music_num
def update_se():
    global sound_num,now_bottom

    if(pyxel.btnp(pyxel.KEY_RIGHT)):
        if sound_num == 0:
            sound_num = 1
            pyxel.play(0,0, False)
        elif sound_num == 1:
            sound_num = 2
            pyxel.play(0,0, False)
        elif sound_num == 2:
            sound_num = 3
            pyxel.play(0,0, False)
        elif sound_num == 3:
            sound_num = 4
            pyxel.play(0,0, False)
        elif sound_num == 4:
            sound_num = 5
            pyxel.play(0,0, False)
        elif sound_num == 5:
            sound_num = 6
            pyxel.play(0,0, False)
        elif sound_num == 6:
            sound_num = 7
            pyxel.play(0,0, False)
    elif(pyxel.btnp(pyxel.KEY_LEFT)):
        if sound_num == 1:
            sound_num = 0
            pyxel.play(0,0, False)
        elif sound_num == 2:
            sound_num = 1
            pyxel.play(0,0, False)
        elif sound_num == 3:
            sound_num = 2
            pyxel.play(0,0, False)
        elif sound_num == 4:
            sound_num = 3
            pyxel.play(0,0, False)
        elif sound_num == 5:
            sound_num = 4
            pyxel.play(0,0, False)
        elif sound_num == 6:
            sound_num = 5
            pyxel.play(0,0, False)
        elif sound_num == 7:
            sound_num = 6
            pyxel.play(0,0, False)

def update_controll():
    #操作方法のボタンを押したか判断
    global bool_controll
    bool_controll = True

def update_option():
    global bool_option
    bool_option = True
        
#タイトル画面で選択式のボタンを実装
def draw_ui_bottom():
        global stage_num, bool_controll,bool_option

        #選択した時に黄色く光る
        if(now_bottom == 1):
            pyxel.blt(32, 120, 1, 60, 200, 64 ,16, 0)
        elif(now_bottom == 2):
            pyxel.blt(32, 140, 1, 60, 200, 64 ,16, 0)
        elif(now_bottom == 3):
            pyxel.blt(32, 160, 1, 60, 200, 64 ,16, 0)

        pyxel.blt(32, 120, 1, 0, 184, 64 ,16, 0)
        pyxel.blt(32, 140, 1, 0, 200, 64 ,16, 0)
        pyxel.blt(32, 160, 1, 80, 240, 64 ,16, 0)
        #選択しているボタンが一番上の時
        if(now_bottom == 1):
            pyxel.blt(24, 120, 1, 64, 184, 72 ,16, 0)
        elif(now_bottom == 2):
            pyxel.blt(24, 140, 1, 64, 184, 72 ,16, 0)
        elif(now_bottom == 3):
            pyxel.blt(24, 160, 1, 64, 184, 72 ,16, 0)
        #ボタンを押せばその項目に行く
        if(now_bottom == 1 and pyxel.btnp(pyxel.KEY_Z)):
            pyxel.play(0,1,False)
            update_stage()
        #操作方法
        elif(now_bottom == 2 and pyxel.btnp(pyxel.KEY_Z)):
            pyxel.play(0,1,False)
            update_controll()
        #オプション
        elif(now_bottom == 3 and pyxel.btnp(pyxel.KEY_Z)):
            pyxel.play(0,1,False)
            update_option()
        #Xを押すとスタート画面に戻る
        if(bool_controll and pyxel.btn(pyxel.KEY_X)):
            pyxel.play(0,2,False)
            bool_controll = False
        #操作方法の画面閲覧中
        elif(bool_controll):
           pyxel.blt(0, 0, 1, 128, 0, 160, 240)

        #オプション画面閲覧中
        if(bool_option and pyxel.btn(pyxel.KEY_X)):
            pyxel.play(0,2,False)
            bool_option = False
        elif(bool_option):

            pyxel.blt(0, 0, 0, 128, 80, 160, 240)
            for i in range(sound_num + 1):
                pyxel.blt(0, 80, 0, 0, 232, 11 + 16*i, 16, 13)
            pyxel.blt(0, 0, 0, 128, 80, 160, 240,0)
            
            update_se()


#ユーザーインターフェース(画面表示)の描写
def draw_ui():
    global health, frame_count, score, now_bottom

    if not stage_num == 3:
        #HP（体力）の描写
        pyxel.blt(5, 5, 1, 0, 224, 80 ,16, 0)
        for i in range(int(health / 10)):
            pyxel.blt(5, 5, 1, 0, 240, 27 + 5*i, 16, 13)
    
    #秒をカウント
    seconds = frame_count // 30
    # #経過時間の描写
    pyxel.text(120, 5, f"Time: {seconds}s", pyxel.COLOR_BLACK)
    
    # #スコア（得点）の描写
    # pyxel.text(5, 15, f"Score: {score}", pyxel.COLOR_BLACK)

#実行
__init__()