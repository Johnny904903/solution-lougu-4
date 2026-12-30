# CF39E What Has Dirichlet Got to Do with That?

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF39E

## 题目描述

你们都知道狄利克雷原理，其要点在于：如果有 $n$ 个盒子却放了不少于 $n+1$ 个物品，那么必定存在某个盒子至少有两个物品。

听说过这个原理但还未掌握相关逻辑思维技巧的 8 岁孩子 Stas 和 Masha 发明了一个游戏。有 $a$ 个不同的盒子和 $b$ 个不同的物品，每一回合玩家可以选择添加一个新盒子或添加一个新物品。每当某位玩家走过一步后，将 $b$ 个物品放入 $a$ 个盒子的方案数不少于给定的数 $n$ 时，该玩家就会输。所有盒子和物品都视为不同。允许有空盒子。

假设双方都采取最优策略，且 Stas 先手，谁会输掉游戏？

## 输入格式

输入仅一行，包含三个整数 $a,b,n$（$1\le a\le 10000$，$1\le b\le 30$，$2\le n\le 10^9$）——分别表示初始盒子数、物品数以及方案数的上限。保证初始时放置方案数严格小于 $n$。

## 输出格式

如果 Masha 赢，输出“Stas”；如果 Stas 赢，输出“Masha”；如果是平局，输出“Missing”。

## 样例

### 样例输入 #1

```text
2 2 10
```

### 样例输出 #1

```text
Masha
```

### 样例输入 #2

```text
5 5 16808
```

### 样例输出 #2

```text
Masha
```

### 样例输入 #3

```text
3 1 4
```

### 样例输出 #3

```text
Stas
```

### 样例输入 #4

```text
1 4 10
```

### 样例输出 #4

```text
Missing
```

## 提示

在第二个样例中，初始方案数为 $3125$。

- 如果 Stas 增加盒子数，他会输，因为 Masha 仍可以继续增加盒子数，等再次轮到 Stas 时，无论他怎么走都会导致失败。
- 但如果 Stas 增加物品数，则无论 Masha 怎么走，都将是失败的。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：CF39E What Has Dirichlet Got to Do with That?

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-03-31 19:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/etfo0d7r

Duel 四罚。

So What Has Dirichlet Got to Do with That?

---

考虑记搜。

不同的球和不同的盒子，允许空盒，对于 $b$ 个球每一个球都刚好有 $a$ 个盒子可以选择，于是方案数显然就是 $a^b$。

对于状态 $(a,b)$，显然从 $(a+1,b)$ 和 $(a,b+1)$ 转移而来。

如果 $a=1$ 且 $(a+1)^b\ge n$，双方会一直增加 $b$ 于是平局。

+ 如果子状态有必败态，那么必胜。
+ 否则如果子状态有平局，那么平局。
+ 否则一定所有子状态都是必胜态，那么必败。

直接转移即可。

注意要剪枝，当 $b=1$ 且 $a^2\ge n$ 时双方的操作是固定的，因此胜负态可以直接算。

于是时间复杂度一定低于 $O(\sqrt n\log n)$，稳过。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int qpow(int a,int b){
    int ans=1;
    while(b){
        if(b&1){
            if(ans*a>=1e9)return 1e9;
            ans*=a;
        }
        if(a>=1e9)return 1e9;
        a*=a;
        b>>=1;
    }
    return ans;
}
int mp[100005][55];
bool vis[100005][55];
int dfs(int a,int b,int n){
    if(vis[a][b])return mp[a][b];
    vis[a][b]=1;
    if(b==1&&a*a>=n)return (((n-a)&1)==1?-1:1);
    if(qpow(a,b)>=n)return mp[a][b]=1;
    if(a==1&&b>35)return mp[a][b]=0;
    int x=dfs(a+1,b,n);
    if(x==-1)return mp[a][b]=1;
    int y=dfs(a,b+1,n);
    if(y==-1)return mp[a][b]=1;
    if(x==0||y==0)return mp[a][b]=0;
    return mp[a][b]=-1;
}
signed main(){
    int a,b,n;
    cin>>a>>b>>n;
    int ans=dfs(a,b,n);
    if(ans==0)puts("Missing");
    else if(ans==-1)puts("Stas");
    else puts("Masha");
    return 0;
}
// 路易斯点点头，一副明白了的模样。
// 然后就这么以指尖推了推单边眼镜，带着知性焕发的表情开口。

//「现在开始去找笨蛋动私刑，请你做好外出准备。」
```

---

### 题解 2：题解 CF39E

- 作者：_edge_（UID 208653）
- 发布时间：2021-09-29 09:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2imb9y80

这是一道博弈论。

难度也没有那么大。

题意大概就是给出 $a$ 和 $b$ 先后手轮流操作，可以将 $a+1$ 或者 $b+1$ ，当前操作之后如果 $a^b \ge n$ 那么操作的那个人输。

这个 …… 将原题意思转化成这个用点组合数学就可以了。

考虑这个问题，我们能想到对于博弈论来说，如果它的后继状态全都是后手输，那么必然当前肯定会输。

否则当前就有可能赢！

那么这个可以很好的用记忆化搜索判断。

另外：不考虑 $a=1$ 或者 $b=1$ 的情况下，当前 $a$ 最大值为 $\sqrt n$，$b$ 的最大值是 $\log_2{n}$。

然后我们按照这样测了一下样例，发觉里面有一个 `Missing`，也就是平局。

大胆猜测这肯定和 $a=1$ 的情况有关，因为只有它的后继状态等于它本身，否则答案肯定是单调递增，也就有可能到达 $n$。

考虑当前 $a=1$ 什么情况下会变成平局，首先当先手发觉我 $a+1$ 的时候是输的，那么我肯定选择 $b+1$ ，那么后手就变为了先手，肯定也是这样考虑的。

然后我们发现了，如果说 $a=1$ 并且 $2^b \ge n$，那么会导致平局。

否则呢？如果说 $a=1$ 且 $2^b < n$ 呢？

那么这种情况下，大胆猜测，是不会发生平局的！

然后按照这么写，就过了。 (

因为当前只能 $a+1$，此时状态变为了 $f_{a+1,b}$，然后这个状态下，肯定会有一个 $b$ 是可以达到先手必胜的，最大的情况下肯定是不会超过 $\log_2{n}$ 的！因为如果超过，那就相当于是白给了后手。

综上得到，只需要判断 $a=1$ 并且 $2^b \ge n$，那么会导致平局。

这样就没有问题了！

```cpp
#include <iostream>
#include <cstdio>
#include <cstring>
#define int long long
using namespace std;
const int INF=1e5+5;
const int INFN=35;
int a,b,n,f[INF][INFN];
// 1 先手必输，2 后手必输，当前全部都是后手必输，那么先手必输
int DFS(int x,int y) {
        int xx=1;
        for (int i=1; i<=y; i++) {
                xx*=x;
                if (xx>=n) return f[x][y]=2;
        }
        if (f[x][y]!=-1) return f[x][y];
        int xxx=DFS(x+1,y);
        if (xxx==2) xxx=DFS(x,y+1);
        return f[x][y]=3-xxx;
}
signed main()
{
        memset(f,255,sizeof f);
        scanf("%lld %lld %lld",&a,&b,&n);
        // b <= log2(n) -> 30
        // a <= sqrt(n) -> 1e5
        // a^b >= n lose
        if (a==1) {
                int xx=1;
                for (int i=1; i<=b; i++)
                        xx*=2;
                if (xx>=n) {cout<<"Missing\n"; return 0;}
        }
        int x=DFS(a+1,b);
        if (x==2) x=DFS(a,b+1);
        if (x==2) cout<<"Stas\n";
        else if (x==1) cout<<"Masha\n";
        else cout<<"Missing\n";
        return 0;
}

```

看到题解区各位 dalao 的代码，我感觉我这个代码应该还行。

如果有问题还请指出！

---

### 题解 3：题解 CF39E 【What Has Dirichlet Got to Do with That?】

- 作者：forxlyq（UID 167431）
- 发布时间：2020-03-27 06:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ncmx3qlw

**题意：**

给出$a^b$，两个人轮流操作，可以$a+1$也可以$b+1$，谁先使得$a^b >= n$则输。

由于题目给的$n$并不大，$1e9$的范围，如果不考虑$a==1$ or $b==1$的情况下

a最大为$sqrt (n)$ ,b最大为$ln(n) / ln(2)$。

所以我们可以处理出所有的$a > 1$ && $b > 1$的情况，$dp[i][j]$表示当前局面为 $i ^ j$下的输赢情况，记忆化搜索一下。

然后便是考虑特殊情况

如果 $a == 1$ && $b > 1$，这种情况可能导致平局，便是两个轮流只在b上操作，导致结果一直为1。

那么我们可以模拟当前是否考虑操作a，由于$a > 1$ && $b > 1$所有情况的输赢已经处理过了。

所以只要当前$a + 1$ , $b$是个必败态，则会考虑操作。否则可能是平局。当然了a也是有个上限的。直接枚举模拟就行。



如果$b == 1$ && $a > 1$，这种情况下同理。

枚举模拟当前是否考虑操作b，如果$a$ , $b + 1$是个必败态，那么会考虑操作。

我们可以处理到上界$sqrt(n)$，因为一旦 $a > sqrt (n)$，只要操作$b$，便会失败。后面的局面就已经确定了。



如果 $a == 1$ && $b == 1$，先手操作$a$的话，便成了$a > 1$ && $b == 1$的局面，操作b的话便 成了$a == 1$ && $b > 1$的局面。

两种情况都处理一下，如果有必胜，肯定先手胜，否则如果有平局，则考虑平局，否则先手败。


```cpp
#include <iostream>
#include <cstdio>
#include <cstring>
#include <map>
#include <vector>
#include <string>
#include <queue>
#include <cmath>
#include <algorithm>
#define Key_value ch[ch[root][1]][0]
using namespace std;
typedef long long LL;
const int N = 35000;
const int M = 31;
int a , b , n , dp[N][M];
// a ^ b >= n ? true : false
bool check (int a , int b , int n) {
    LL ret = 1LL;
    for (int i = 0 ; i < b ; i ++) {
        ret = ret * a;
        if (ret <= 0 || ret >= n) 
            return true;
    }
    return false;
}
int dfs (int a , int b) {
    if (dp[a][b] != -1) return dp[a][b];
    if (check (a , b , n)) {
        return dp[a][b] = 1;
    }
    int ret = 0;
    ret |= ! dfs (a + 1 , b);
    ret |= ! dfs (a , b + 1);
    return dp[a][b] = ret;
}
bool b_is_one (int a , int b = 1) {
    int up = sqrt (n - 0.0000001);
    int turn = 0;
    while (a <= up) {
        if (dp[a][b + 1] == 0) {
            return turn == 0;
        }
        a ++;turn = 1 - turn;
    }
    int remain = n - 1 - a;
    turn = (turn + remain) % 2;
    return turn;
}
int a_is_one (int b , int a = 1) {
    if (check (a , b , n)) return 0;
    else {
        int turn = 0;
        for ( ; !check (2 , b , n) ; b ++) {
            if (dp[a + 1][b] == 0) {
                if (turn == 0) return 1;
                else return -1;
            } 
            turn = 1 - turn;
        }
        return 0;
    }
}
int main () {
    #ifndef ONLINE_JUDGE
        freopen ("input.txt" , "r" , stdin);
        // freopen ("ouput.txt" , "w" , stdout);
    #endif
    memset (dp , -1 , sizeof (dp));
    cin >> a >> b >> n;
    if (check (a , b , n)) {
        puts ("Masha");
        return 0;
    }
    for (int i = 2 ; i < N ; i ++) {
        for (int j = 2 ; j < M ; j ++) {
            dp[i][j] = dfs (i , j);
        }
    }
    if (a !=1 && b != 1) {
        puts (dp[a][b] ? "Masha" : "Stas");
        return 0;
    }
    if (a == 1 && b == 1) {
        int c = a_is_one (b + 1) , d = b_is_one (a + 1);
        if (c < 0 || d == 0) puts ("Masha");
        else if (c == 0) puts ("Missing");
        else puts ("Stas");
    }
    else if (b == 1) {
        puts (b_is_one (a) ? "Masha" : "Stas");
    }
    else if (a == 1) {
        int c = a_is_one(b);
        if (c == 0) puts ("Missing");
        else if (c == 1) puts ("Masha");
        else puts ("Stas");
    }
    return 0;
}

```
如有错误，请斧正！

---

### 题解 4：题解：CF39E What Has Dirichlet Got to Do with That?

- 作者：htjiajia（UID 1776248）
- 发布时间：2026-11-25 21:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1qbick2g

博弈论 + DP + 二分水题，~~不是水在哪儿~~。

该游戏中，$b$ 个不同物品放进 $a$ 个不同盒子的方案总数为 $a^b$。玩家每回合只能选择增加一个盒子或者增加一个物品。行动完成之后，如果方案数大于等于 $n$，行动方直接输。

博弈状态分为三类：必胜态、必败态和平局态。平局代表存在一条可以无限进行的路线，永远不会让 $a^b\ge n$。

由于 $b$ 的范围很小，可以先二分得到对每个 $b$ 来说，满足 $a^b<n$ 的最大合法盒子数量。之后从大到小逆序 DP，根据后继状态推导出当前状态是必胜、必败还是平局。

最后查询初始 $(a,b)$ 的状态：若是必胜态则 Stas 获胜，必败态则 Masha 获胜，平局输出 `Missing`。

~~代码还是太难写了。~~

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int a,b,n,dp[100000][32],maxn,maxa[32];
bool check(int a,int b,int n){
    int res=1;
    for(int i=0;i<b;i++){
        res*=a;
        if(res>=n){
            return 1;
        }
    }
    return res>=n;
}
int getmax(int b,int n){
    int l=1,r=100000,ans=0;
    while(l<=r){
        int mid=(l+r)/2;
        if(!check(mid,b,n)){
            ans=mid;
            l=mid+1;
        }else{
            r=mid-1;
        }
    }
    return ans;
}
signed main(){
    cin>>a>>b>>n;
    while((1LL<<(maxn+1))<n)maxn++;
    if(b>maxn){
        cout<<"Missing";
        return 0;
    }
    for(int i=2;i<=maxn;i++){
        maxa[i]=getmax(i,n);
    }
    for(int i=maxn;i>=2;i--){
        int amax=maxa[i];
        for(int j=amax;j>=1;j--){
            bool f=0,f2=0;
            int na=j+1,nb=i;
            if(!check(na,nb,n)){
                int res=dp[na][nb];
                if(res==0){
                    f=1;
                }else if(res==2){
                    f2=1;
                }
            }
            na=j;
            nb=i+1;
            if(!check(na,nb,n)){
                int res;
                if(nb>maxn){
                    res=2;
                }else{
                    res=dp[na][nb];
                }
                if(res==0){
                    f=1;
                }else if(res==2){
                    f2=1;
                }
            }
            if(f){
                dp[j][i]=1;
            }else if(f2){
                dp[j][i]=2;
            }else{
                dp[j][i]=0;
            }
        }
    }
    int res;
    if(b==1){
        int maxn=getmax(2,n);
        if(a>maxn){
            res=(((n-1)-a)%2==1)?1:0;
        }else{
            for(int i=maxn;i>=1;i--){
                bool f=0,f2=0;
                int na=i+1;
                int res2;
                if(na>maxn){
                    res2=(((n-1)-na)%2==1)? 1 : 0;
                }else{
                    res2=dp[na][1];
                }
                if(res2==0){
                    f=1;
                }else if(res2==2){
                    f2=1;
                }
                int res3;
                if(2>maxn){
                    res3=2;
                }else{
                    res3=dp[i][2];
                }
                if(res3==0){
                    f=1;
                }else if(res3==2){
                    f2=1;
                }
                if(f){
                    dp[i][1]=1;
                }else if(f2){
                    dp[i][1]=2;
                }else{
                    dp[i][1]=0;
                }
            }
            res=dp[a][1];
        }
    }else{
        res=dp[a][b];
    }
    if(res==1){
        cout<<"Masha";
    }else if(res==0){
        cout<<"Stas";
    }else{
        cout<<"Missing";
    }
    return 0;
}
```

---

### 题解 5：题解：CF39E What Has Dirichlet Got to Do with That?

- 作者：HermesShine（UID 1637425）
- 发布时间：2026-08-17 20:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8wis8diq

## 题目大意

有 $a$ 个盒子和 $b$ 个不同的物品，每个回合玩家可以选择增加一个盒子或增加一个物品，但需要保证方案数 $a^b \le n$，否则这位玩家则输了。Stas 先手，双方最优，问谁输掉游戏，或是否平局。

## 思路

设每一个状态为 $(a,b)$，那么可以转移到 $(a+1,b)$ 或 $(a,b+1)$。当某个状态 $a^b \ge n$ 时，这个玩家输。

使用记忆化搜索 $dfs(a,b)$：

1. 返回 $0$ 表示：当前玩家输。
2. 返回 $1$ 表示：当前玩家赢。
3. 返回 $2$ 表示：表示平局。

首先如果 $a^b \ge n$，则玩家输了，返回 $0$。否则，尝试二种操作：

1. 加一个盒子：$dfs(a+1,b)$。
2. 加一个物品：$dfs(a,b+1)$。

这里还需要考虑二个特殊情况：

1. $a=1$ 时，怎么加 $b$ 都安全，但是加 $a$，可能会大于 $n$，但是加的越多，怎 $a^b$ 会越来越接近 $n$，知道超越。没有人会去选，则平局，不需要一直跑下去。
2. $b=1$ 时，如果 $a^2 \ge n$，就输了，否则就只能每次加 $a$，根据剩余步数 $n-a$ 的奇偶性判断胜负（奇数步当前输，偶数步对手输）。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N = 20005;
const int INF = 1e9;
int a, b, n;
int dp[N][35];
bool check(ll x, ll y) {
    ll res = 1;
    for (int i = 0; i < y; i++) {
        res *= x;
        if (res >= n) return 1;
    }
    return 0;
}
int dfs(int x, int y) {
    if (dp[x][y] != -1) return dp[x][y];
    if (check(x, y)) return dp[x][y] = 0;
    int r1 = -1, r2 = -1;
    if (!check(x + 1, y)) r1 = dfs(x + 1, y); 
    if (!check(x, y + 1)) r2 = dfs(x, y + 1); 
    if (r1 == 0 || r2 == 0) return dp[x][y] = 1;
    if (r1 == 2 || r2 == 2) return dp[x][y] = 2;
    return dp[x][y] = 0;
}
int solve_a1(int y) {
    if (check(2, y)) return 2;
    int r1 = dfs(2, y);      
    int r2 = solve_a1(y + 1); 
    if (r1 == 0 || r2 == 0) return 1;
    if (r1 == 2 || r2 == 2) return 2;
    return 0;
}
int solve_b1(int x) {
    if (check(x, 2)) { // 如果 a^2>=n，就根据n-a判断奇偶定胜负
        ll d = n - x; 
        if (d % 2 == 1) return 0; 
        else return 1;            
    }
    // 否则，就继续
    int r1 = dfs(x + 1, 1);   
    int r2 = dfs(x, 2);       
    if (r1 == 0 || r2 == 0) return 1;
    if (r1 == 2 || r2 == 2) return 2;
    return 0;
}
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> a >> b >> n;
    memset(dp, -1, sizeof(dp));
    int ans;
    if (a == 1) ans = solve_a1(b);
    else if (b == 1) ans = solve_b1(a);
    else ans = dfs(a, b);
    if (ans == 0) cout << "Stas\n";   
    else if (ans == 1) cout << "Masha\n"; 
    else cout << "Missing\n";         
    return 0;
}
```

---

### 题解 6：What Has Dirichlet Got to Do with That?

- 作者：Andy1101（UID 1056507）
- 发布时间：2025-01-23 22:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ogx7ro1i

# [题目传送门](https://www.luogu.com.cn/problem/CF39E)
# 思路
约定：我们定义 $f_{x,y}$ 为此时的状态，$f_{x,y}=1$ 表示先手胜，$f_{x,y}=2$ 表示后手胜。

根据题目可知，每种情况的方案数为 $a^b$。
## 两种特判情况
1. 当 $a=1$ 且 $2^b \ge n$ 时，两个人只能一直加 $b$，此时两人都无法获胜，即为平局。
2. 当 $a^2 \ge n$ 且 $b=1$ 时，此时两人只能不停加 $a$，直到有一个人加到 $n$。不难发现当 $n-a$ 是奇数时，先手胜，否则后手胜。
## 普通转移
不难发现，若在某一状态下的后面所有情况全输，则此时操作者赢。反之，若在某一状态下的下一步可以赢，则此时操作者输。于是我们可以得到如下转移方程：
$$f_{x,y}=3 - \min(f_{x+1,y} \ , \ f_{x,y+1})$$

# AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=1e5+4;
const int M=30+25;
int f[N][M];
ll a,b,n;
ll ksm(ll a,ll b)
{
	ll ans=1;
	while(b)
	{
		if(b&1) ans=ans*a;
		a=a*a;
		b>>=1;
	}
	return ans;
}
int dfs(int x,int y)
{
	if(ksm(x,y)>=n) return f[x][y]=2;
	if(f[x][y]!=0) return f[x][y];
	return f[x][y]=3-min(dfs(x,y+1) , dfs(x+1,y));
}
string ans[3]={"","Stas","Masha"};
int main()
{
	memset(f,0,sizeof f);
	cin >>a>>b>>n;
	if(a==1 && ksm(2,b)>=n) cout <<"Missing";
	else if(ksm(a,2)>=n && b==1)
	{
		if((n-a)%2!=0) cout <<ans[1];
		else cout <<ans[2];
	}
	else cout <<ans[dfs(a,b)];
	return 0;
}

```

---

### 题解 7：题解：CF39E What Has Dirichlet Got to Do with That?

- 作者：AmaoFox（UID 513997）
- 发布时间：2024-09-02 21:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m25fpq72

## 题目大意
有 $a$ 个不同的盒子和 $b$ 个不同的物品。两人交替进行添加一个新盒子或者新的物体。如果加完以后，所有放置球的方案数 $\ge n$，游戏结束，最后操作的人输掉。

## 做法

根据十二重计数法（？），每个球放在每一个不同的盒子里面都是不一样的方法。所以，假设现在有 $x$ 个盒子和 $y$ 个物品，则第一个物品就有 $x$ 种方法，再放一个物品则有 $x^2$ 种方法……所有的物品一共有 $x^y$ 种方法。

幂次的增长是迅速的。容易发现当 $x=2$ 的时候 $y$ 的最大值就已经很小了。所以，我们可以定义一个 $sg_{i,j}$ 表示当有 $i$ 个盒子和 $j$ 个球的时候，是否是先手必胜，$1$ 为必胜，$0$ 为必败。

如果 $i^j\ge n$，那么显然 $sg_{i,j}$ 为 $1$。因为他没必要再操作了。  
否则，如果在 $sg_{i+1,j}$ 和 $sg_{i,j+1}$ 中有一个为 $0$，那么 $sg_{i,j}$ 即为 $1$。因为先手可以通过把 $\{i,j\}$ 的状态转移到对应的为 $0$ 的状态，从而令下一个人必败。  
否则，$sg_{i,j}$ 为 $0$。

---

此时仔细观察样例，发现其中有平局的情况。手推一下，发现如果输入的 $a\ge2$，那么接下来不管进行什么操作，总方案数只会增加。

那么，假设 $a=1$，如果给 $a$ 增加 $1$ 以后，$a^b$（也即 $2^b$）就已经不小于 $n$ 了，那么先手肯定会选择给 $b$ 增加 $1$。同时，后手也会有相同的操作。这样，操作将会无休止地进行下去，这是唯一平局的方式。如果给 $a$ 增加 $1$ 以后，$a^b$ 仍然小于 $n$，那么总有一个人会为了胜利而在某一步给 $a$ 增加 $1$。

~~所以这题和抽屉原理有什么关系？~~

---

