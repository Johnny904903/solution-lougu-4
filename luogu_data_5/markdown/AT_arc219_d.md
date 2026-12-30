# AT_arc219_d [ARC219D] Grid Game

- 难度：提高+/省选−（difficulty=5）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc219_d

## 题目描述

有一个 $N \times N$ 的网格。第 $i$ 行从上往下，第 $j$ 列从左往右的格子记作格子 $(i, j)$。格子 $(i, j)$ 初始包含 $A_{i, j}$ 颗石子。

Alice 和 Bob 用这个网格玩如下游戏。

- 由 Alice 先手，两人轮流操作。
- 每一回合，当前玩家选择一个格子，并把其中至少 $1$，至多 $K$ 颗石子一起移动到相邻的上方或左方的格子。具体分为以下几步：
    1. 选择一个包含至少 $1$ 颗石子的 $(i, j)$ 格子。不能选择 $(1, 1)$。
    2. 设该格子当前有 $c$ 颗石子，选择一个整数 $x$，满足 $1 \le x \le \min(c, K)$。
    3. 选择目的地为上方的 $(i-1, j)$（如果存在）或左方的 $(i, j-1)$（如果存在），然后将格子 $(i, j)$ 的 $x$ 颗石子全部取出并移动到目标格子中。

无法进行操作的一方判负。

请判断在两人都采取最优策略的情况下，哪一方会取得胜利。

给出 $T$ 组测试数据，请依次求出每组的答案。

## 输入格式

输入按如下格式给出：

> $T$   $\text{case}_1$   $\text{case}_2$   $\vdots$   $\text{case}_T$

每组数据格式如下：

> $N$   $K$   $A_{1,1}$   $A_{1,2}$   $\ldots$   $A_{1,N}$   $A_{2,1}$   $A_{2,2}$   $\ldots$   $A_{2,N}$   $\vdots$   $A_{N,1}$   $A_{N,2}$   $\ldots$   $A_{N,N}$

## 输出格式

按照输入顺序，每组测试数据输出一行答案。

对于每组数据，如果在双方均采取最优策略时 Alice 获胜，则输出 `Alice`；否则输出 `Bob`。

## 样例

### 样例输入 #1

```text
3
2 2
0 1
3 2
3 1
1 1 1
1 1 1
1 1 1
4 4
3 8 5 3
4 2 0 6
0 9 10 4
1 9 7 10
```

### 样例输出 #1

```text
Alice
Bob
Alice
```

## 提示

### 样例解释 1

考虑第一组测试数据。

例如，游戏可能按照如下方式进行（注意玩家未必总是采取最优策略）：

- Alice 回合：选 $(2, 2)$，拿出 $2$ 颗石子，移动到 $(1, 2)$。
- Bob 回合：选 $(1, 2)$，拿出 $2$ 颗石子，移动到 $(1, 1)$。
- Alice 回合：选 $(2, 1)$，拿出 $2$ 颗石子，移动到 $(1, 1)$。
- Bob 回合：选 $(2, 1)$，拿出 $1$ 颗石子，移动到 $(1, 1)$。
- Alice 回合：选 $(1, 2)$，拿出 $1$ 颗石子，移动到 $(1, 1)$。
- Bob 回合：此时无法行动，Bob 输。

在最优策略下，Alice 总是可以取得胜利。因此本组输出 `Alice`。

### 数据范围

- $1\le T$
- $2\le N\le 100$
- $1\le K\le 10^9$
- $0\le A_{i,j}\le 10^9$
- 所有数据的 $N^2$ 之和不超过 $3\times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-14 13:54
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/1ebnth18

考察你有没有见过阶梯博弈。

绷不住了 ABD 耗时 20min 然后 C 90min 这一块。

---

对棋盘黑白染色，此时黑格子一步后必然进入白格子，白格子同理。

我们令 $(1,1)$ 是黑格子。

如果选择一个黑格子操作，那么对手对称操作一定可以把你移出来的棋子移回另一个黑格子，最后全部聚集在 $(1,1)$ 上。

所以黑格子不影响答案。

然后每个白格子都可以取出 $[1,k]$ 个石子扔进黑格子。

所以变成对于所有白格子的巴什博奕。

$\text{SG}$ 函数套上去容易知道 $a_{i,j}$ 的 $\text{SG}$ 值是 $a_{i,j}\bmod(k+1)$。

然后把所有的 $\text{SG}$ 值异或起来就好了。

```cpp
inline void solve(){
    int n,k;
    cin>>n>>k;
    k++;
    int ans=0;
    for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++){
        int x;
        cin>>x;
        x%=k;
        if((i+j)&1)
        ans^=x;
    }
    if(ans)cout<<"Alice\n";
    else cout<<"Bob\n";
}
// 刚才以黑雾姿态现身的〈兽〉，该赋予它的名字是〈织光的第十四兽（Vincula）〉。
```

---

### 题解 2：AT_arc219_d 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-02 21:30
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hos5l8d6

- 想了解更多有关 Nim 游戏和 SG 函数的知识？
    - 推荐阅读[此文章](https://www.luogu.com.cn/article/qzywo77y)，本篇题解也节选于此。

没绷住之 Bachet 套上阶梯 Nim 再塞进一个网格图里，什么神秘大嵌套啊。

先不考虑网格图，如果是 Bachet 套上阶梯 Nim 该怎么做呢？很简单的，我们把 Bachet 里的 $\bmod (k+1)$ 做在阶梯 Nim 里的每个 $a_i$ 上，再照常让奇数位的 $a_i$ 异或起来判断就行。证明也是简单的，在阶梯 Nim 的基础上，如果对方移动了 $x$ 枚石子且原堆含有 $> k$ 枚石子时，我方可以在同样堆做同样动作移动 $k+1 - x$ 枚石子，这样就**等价于消除了对方操作**。

那么，现在有了一个网格图，怎么办呢？也是简单的，想到黑白染色，就能发现每步操作都是在两个不同色格子之间互相移动，最后移动到 $(1,1)$ 的值等价于**被彻底移走**。令 $(1,1)$ 位置为**黑格**，则这等价于**黑格为偶数位置、白格为奇数位置**的带个数限制（即套上 Bachet 游戏）的阶梯 Nim 游戏，直接做就行了。更具体的，黑格是 $(i+j)$ 为偶数的格子 $(i,j)$ 而白格是 $(i+j)$ 为奇数的格子 $(i,j)$。

::::success[code && [submission](https://atcoder.jp/contests/arc219/submissions/76352521)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
int T,n,k,sum;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    T=read();
    while(T--){
        n=read(),k=read(),sum=0;
        for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++){
                int x=read()%(k+1);
                if((i+j)%2==1)sum^=x;
            }
        if(sum)cout<<"Alice\n";
        else cout<<"Bob\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-14 18:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ydnhufj9

赛时早知道先开 D 了，在 C 上浪费了好多时间，草。

先考虑一种情况：阶梯 Nim，但是限制每次最多移动 $k$ 个。

那么就是这么个情况：注意到所有石子堆的颗数都可以取模 $k+1$，原因是比较显然的：如果你被 $k$ 个的条件限制住了，不能采用正常阶梯 Nim 的策略，设对手移动了 $c$ 个，你可以移动 $k+1-c$ 个来撤掉对手的操作。

接下来扩展到网格上。发现网格上和链上其实并没有区别，一样是采用阶梯 Nim 的策略：转化为正常 Nim，与 $(1,1)$ 曼哈顿距离为奇数的点移到偶数的点就是取掉，偶数移到奇数就移动回偶数撤掉操作。

于是就做完了。

省流：将所有数对 $k+1$ 取模，然后将与 $(1,1)$ 曼哈顿距离为奇数的所有数异或起来，为 $0$ 则 Bob 胜，否则 Alice 胜。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=5e5+10,mod=998244353;
void solve()
{
	int n,k;
	cin>>n>>k;
	int x=0;
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++)
	{
		int a;
		cin>>a;
		if((i+j)&1) x^=(a%(k+1));
	}
	if(x!=0) cout<<"Alice\n";
	else cout<<"Bob\n";
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 4：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：qwq_miao（UID 1421829）
- 发布时间：2026-05-14 06:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ge1jkmf3

挺简单的。

# 思路


公平组合游戏。

我们将棋盘上的格子按 $(i+j)$ 的奇偶性分层进行处理。

对于每个格子 $(i,j)$，他的权值是：

$w(i,j) = A_{i,j} \bmod (K+1)$，当 $(i+j) \bmod 2 = 1$；

$w(i,j) = 0$，当 $(i+j) \bmod 2 = 0$。

再计算总的异或和：

$sg = \bigoplus_{i=1}^{n} \bigoplus_{j=1}^{n} w(i,j)$。

- 若 $sg \not= 0$，则 Alice 获胜；

- 若 $sg = 0$，则 Bob 获胜。

那总结上面的就是如下这个数学推导出的结论：

$sg=\bigoplus\limits_{i=1}^n\bigoplus\limits_{j=1}^n \left( A_{i,j}\bmod (K+1) \right) \cdot [(i+j)\bmod 2=1]$

若 $sg\neq0$ 则 Alice 胜，否则 Bob 胜。

:::info[AC code]
```
#include <bits/stdc++.h>
#define int long long
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
using namespace std;
typedef long long ll;
typedef pair<int, int> PII;
const int N = 4e6 + 7;
const int MOD = 998244353;
const int INF = 0X3F3F3F3F;
// const int dx[] = {-1, 1, 0, 0, -1, -1, +1, +1};
// const int dy[] = {0, 0, -1, 1, -1, +1, -1, +1};
const int dx[] = {-1 , 1 , 0 , 0} ;
const int dy[] = {0 , 0 , -1 , 1} ;

inline int read ()
{
	int s = 0 , w = 1 ;
	char ch = getchar () ;
	while (ch < '0' || ch > '9')
	{
		if (ch == '-')
			w = -1;
		ch = getchar () ;
	}
	while (ch >= '0' && ch <= '9')
	{
		s = s * 10 + ch - '0' ;
		ch = getchar ();
	}
	return s * w ;
}
inline void write (int x)
{
	if (x < 0) putchar ('-') , x = -x ;
	if (x > 9) write (x / 10) ;
	putchar (x % 10 + '0') ;
	return ;
}

signed main()
{
	fst ;
    int t ;
    cin >> t ;
    while (t --)
    {
        int n ;
        int k ;
        cin >> n >> k ;
        int s = 0 ;
        for (int i = 1 ; i <= n ; i ++)
        {
            for (int j = 1 ; j <= n ; j ++)
            {
                int a ;
                cin >> a ;
                if ((i + j) & 1)
                {
                    s = s ^ (a % (k + 1)) ;
                }
            }
        }
        if (s)
        {
            cout << "Alice" ;
        }
        else
        {
            cout << "Bob" ;
        }
        cout << endl ;
    }
    return 0;
}
```
:::

---

### 题解 5：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：_pig_（UID 989034）
- 发布时间：2026-05-13 20:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mi11r9l6

$\Large\text{Solution}$

神秘的博弈。

对于 $i+j$ 为偶数的格子（下简称偶数格子，奇数格子同理），每次挪动到奇数格子后另一人都可以再将其挪动到另一个偶数格子上，所以偶数格子上的棋子实际是没有影响的。

那么对于奇数格子，我们只需要把上面的石子挪到偶数格子上，那么就可以把问题等价转换为 **从若干堆石子中，每次选一堆取出 $\left[1,k\right]$ 个石子，问谁最后把石子取完**。这样的话可以先让每次先后手一回合拿走 $k+1$ 个石子（类似巴什博弈），然后就是 Nim 游戏了。

所以所有奇数格子的石子数对 $k+1$ 取模后异或起来，为 $0$ Bob 赢，否则 Alice 赢。

代码太短不给了。

---

### 题解 6：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2026-05-13 13:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5upxa9p1

考虑策略偷取。我们发现，如果一个格子 $(i,j)$ 到 $(1,1)$ 距离为偶数，那么先手随便走，后手只要跟着偷先手的走法，最后还是得让给先手操作，没有交换先后手，所以距离为偶数的格子对答案没有影响。

我们现在只考虑奇数的格子，这个就相当于每次取不超过 $k$ 的 Nim 游戏（即为 Bachet 游戏）了。先手随便拿走，然后就到了偶数位置，移动到偶数位置就没影响了，所以可以看做删去若干石子。

而只能拿不超过 $k$ 的 Nim 游戏，只要把每一堆石子数量 $a_i$ 当做 $a_i \bmod (k+1)$ 之后考虑原版 Nim 游戏即可。因为我先手拿 $x$ 个丢掉，后手跟着拿走 $k+1-x$ 个相当于局面不变轮到先手了。

而原版 Nim 游戏结论是判断石子的异或和是否为 $0$。故本题只要判断 $i+j$ 为奇数的石子 $a_{i,j} \bmod(k+1)$ 的异或和是否为 $0$。

<https://atcoder.jp/contests/arc219/submissions/75703839>

---

### 题解 7：题解：AT_arc219_d [ARC219D] Grid Game

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-05-21 16:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eaqg0bdj

## Solution
很板的题。主要考察对博弈论模型的掌握熟悉度。不熟悉的看我的[文章](https://www.luogu.com.cn/article/iyc4d5v4)。  
先考虑整体，一个显然的二维阶梯 Nim 游戏，只需要将坐标和相加是奇数的位置的 sg 函数给异或起来看看是不是 $0$ 就行了。再分别看每一个位置，考虑求 sg 函数，显然的巴什博弈，sg 函数的值就是 $a_{i,j} \bmod (k + 1)$。对每个位置求出 sg 值求异或和就行了。  
时间复杂度 $O(nk)$。
## AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
#define sort stable_sort
ll read()
{
    ll k=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9')
    {
        if(c=='-')f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
int n,k,a,ans;
void solve()
{
    n=read(),k=read()+1,ans=0;
    for(int i=1;i<=n;++i)for(int j=1;j<=n;++j)
    {
        a=read();
        if((i+j)%2==1)ans^=(a%k);
    }
    cout<<(ans==0?"Bob\n":"Alice\n");
}
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    int T=read();
    while(T--)solve();
    return 1;
}
```

---

