# AT_arc205_b [ARC205B] Triangle Toggle

- 难度：提高+/省选−（difficulty=4）
- 标签：欧拉回路, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc205_b

## 题目描述

有一个包含 $N$ 个顶点的完全图，顶点编号为 $1$ 到 $N$。每条边被染成黑色或白色。对于 $i=1,2,\ldots,M$，第 $U_i$ 与 $V_i$ 之间的边被染成黑色，其余所有边都被染成白色。

你可以执行以下操作任意次（也可以不执行）：

- 选择一组三个整数 $(a, b, c)$，满足 $1 \le a < b < c \le N$，然后对以下三条边进行翻转（白变黑，黑变白）：
    - 顶点 $a$ 与 $b$ 之间的边
    - 顶点 $b$ 与 $c$ 之间的边
    - 顶点 $a$ 与 $c$ 之间的边

请在适当进行操作后，求出最多可以有多少条黑色的边。

## 输入格式

输入按照以下格式从标准输入读入：

> $N\ M$  
> $U_1\ V_1$  
> $U_2\ V_2$  
> $\vdots$  
> $U_M\ V_M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 1
1 2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
7 3
1 2
2 3
3 6
```

### 样例输出 #2

```text
20
```

### 样例输入 #3

```text
123123 0
```

### 样例输出 #3

```text
7579575003
```

## 提示

### 样例解释 1

通过如下两步操作，可以使黑边数量达到 $5$：

- 选择 $(a, b, c)=(1,3,4)$。此时有以下四条黑边：
    - $1$ 与 $2$ 之间的边
    - $1$ 与 $3$ 之间的边
    - $1$ 与 $4$ 之间的边
    - $3$ 与 $4$ 之间的边
- 选择 $(a, b, c)=(2,3,4)$。此时有以下五条黑边：
    - $1$ 与 $2$ 之间的边
    - $1$ 与 $3$ 之间的边
    - $1$ 与 $4$ 之间的边
    - $2$ 与 $3$ 之间的边
    - $2$ 与 $4$ 之间的边

无法让黑边数量超过 $5$，因此输出 $5$。

### 样例解释 3

请注意溢出问题。

### 数据范围

- $3\le N\le 2\times 10^5$
- $0\le M\le 2\times 10^5$
- $1\le U_i < V_i \le N$
- $(U_i, V_i) \neq (U_j, V_j)\ (i \neq j)$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：The solution of「[ARC205B] Triangle Toggle」

- 作者：wendywan（UID 1357680）
- 发布时间：2025-12-12 19:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8da8gcqk

# $\textup{[ARC205B] Triangle Toggle}$

[luogu](https://www.luogu.com.cn/problem/AT_arc205_b) [ATcoder](https://atcoder.jp/contests/arc205/tasks/arc205_b)

计数题，但是 ad-hoc 感觉挺难~~蓝~~。

证了我三个小时，一个晚修啥题没补破防了。

---

## $\textup{Description}$

给定**完全图**中有黑边白边，定义每次操作可以选择三个点并将其连的边颜色分别颠倒，问图中最大黑边数量。

---

## $\textup{Solution}$

先给结论，再做证明。

:::success[$\textup{Answer.}$]

令 $cnt = \left\{ v \in \{1,2,\dots,N\} \,\middle|\, \deg(v) \bmod 2 = N \bmod 2 \right\}$，其中 $\deg$ 表示一个点的黑边出度数。

则答案

$$
ans = \frac{N \cdot ( N - 1 )}{2} - \frac{cnt}{2} 
$$

:::

:::info[$\textup{Proof.}$]

先给个性质。

选取顶点 $a$，与它相连的边是 $(a, b)$ 和 $(b, c)$，为两条。

此时每次如果一种颜色的总变数加一，则另一种减一。

而在这个“三角形”中，会有两个点受到一条边的影响。

稍微操作一下也可以得出，**每个点的黑边度数奇偶性是恒不变的**。

接着我们发现当前这个点一共会连 $N-1$ 条边，在理想状态下，所有边都变黑。

于是达到理想状态的前提即为**这个点出边和 $N - 1$ 的奇偶性相同**。

> 在代码实现中，我们直接看它和 $N$ 的奇偶性如果相同就判定为白边，减少答案。

确定了答案可能最大值，接着证明我们变换一定能达到这个答案。

如果存在一个点连了两个白边，那么操作后当前点最多连了一条白边。

考虑归纳法，当前这个图操作过后剩下的白边我们就不动它了，这样最多就浪费一个边对吧。

且每次操作都是把目标点奇偶性相同的切换比较优。

留下来的就是一个纯白边的图了。

**最后讲一下为什么要除以二**。

因为将白边两两配对，就是一半。

:::

---

:::success[[$\textup{Code}$](https://atcoder.jp/contests/arc205/submissions/71635923)]

```cpp
#include<bits/stdc++.h>
#define IOS \
ios::sync_with_stdio(false);\
cin.tie(0);\
cout.tie(0);
#define int long long
using namespace std;
const int MAXN = 2e5 + 5;
int N, M;
int in[MAXN];
signed main(){
    IOS;
    cin >> N >> M;
    for( int i = 1; i <= M; i ++ ){
        int a, b;
        cin >> a >> b;
        in[a] ++, in[b] ++;
    }
    int ans = N * ( N - 1 ), cnt = 0;
    for( int i = 1; i <= N; i ++ )
        if( in[i] % 2 == N % 2 ) ans -= 1;
    cout << ans / 2;
    return 0;
}
```

:::

---

# $\textup{Last}$

审核管理员辛苦了，如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出或[找我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗?

QWQ。

谢谢你看到这里~

---

### 题解 2：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：_Leehom_（UID 994729）
- 发布时间：2025-10-12 20:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/qq8qqq1y

为啥都秒了，我觉得超级超级难，可以蓝。

首先我们要知道一个度数均为偶数的图是可以用欧拉回路走完的，然后欧拉回路是几个环拼起来的。

题目给的操作可以翻译为三元环反转，然后如果反转了 $(x, y, z)$ 再反转 $(z, y, a)$ 就变成了四元环反转，同理五元六元都是可以通过一些操作达成的。

然后操作就变成了可以反转大小任意的环，我们无视黑边用白边建图，然后题目就变成了在这个图上用操作消掉最多的边，这里反转白边就变成了消掉一条边，反转黑边就变成了添加一条边，所以每次操作会将这个环上的点的度数加上或者减去二，我们观察到如果一个点连的白边的数量与 $n - 1$ 模二同余，那么是可以将连接的所有白边都给消掉的，反之无论怎么消最后最少都会剩下一条白边，因为每次变化都是二，所以每个点连出去的白边最少是 `(n - 1) % 2 != (deg[i])`，只需要记录每个点的度数。

---

### 题解 3：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-11-27 18:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/193fr0bv

分讨后容易发现每次操作不改变某个点相邻白边数量奇偶性。

统计每个点的黑边度数，计算白边度数。

试构造发现一定有办法把某个点的白边两两消除。

于是最少剩余白边数量就是白边度数为奇数的点数的一半。

显然一个边会给整张图的度数带来 $2$ 的贡献，因此是一半。

于是总边数减去白边数就做完了。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int read(){
    int sum=0,fish=1;
    char c=getchar();
    while((c<'0'||c>'9')&&c!='-')c=getchar();
    if(c=='-')fish=-1,c=getchar();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=getchar();
    return sum*fish;
}
void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
int f[200005];
void solve(){
    int n,m;
    cin>>n>>m;
    while(m--){
        int u,v;
        cin>>u>>v;
        f[u]++;
        f[v]++;
    }
    int sum=0;
    for(int i=1;i<=n;i++){
        f[i]=n-1-f[i];
        sum+=f[i]&1;
    }
    cout<<(n*(n-1)-sum)/2;
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 潘丽宝哼笑一声。
//「没有什么骗不骗的。既然是永远不会醒来的梦，那就跟现实没有两样。我为了我们的世界著想，把你从可以和家人团聚的世界拖了出来。我所做的就只有这样而已。」

//「……你还在坚持那种主张啊？」

//「我们奋战的结果顺便救到你们是无所谓，要赋予这件事高尚的意义也是你们的自由。但是，不要把我们牵扯进去。」
```

---

### 题解 4：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-09-06 21:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lmk98iqv

## AT_arc205_b [ARC205B] 变换三角形 题解

[题目链接](https://www.luogu.com.cn/problem/AT_arc205_b)

### 题目大意

给出一个 $N$ 个节点的完全图，其中 $M$ 条边染成黑色，其余白色。可以任意执行一下操作：选择三个点，并将三个点之间的三条边翻转颜色。问可能的最大黑边数量。

### 思路及实现

发现一个性质，进行此操作时，选中的三个点其连接的黑色边数量奇偶性不变。可能连上两个黑边、删除两个黑边或者其实不变，这说明我们可以在每个节点黑度数奇偶性保证不变的情况下尽可能多的连边。

如果完全图全部染成黑色，则有 $\frac{N(N-1)}{2}$ 条边，每个节点可以连接 $N - 1$ 条黑边。但是并不一定就是这样美好，何时不能达成呢？当其要求的奇偶性和 $N - 1$ 不同，也就是和 $N$ 相同时，需要仅连接 $N - 2$ 条边。最后注意这个影响一定有偶数个点对，所以除以二。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll N, M, U, V, deg[200005], cnt = 0, ans;
int main()
{
	scanf("%lld%lld", &N, &M);
	for (int i = 1; i <= M; i++)
	{
		scanf("%lld%lld", &U, &V);
		deg[U]++;
		deg[V]++;
	}
	for (int i = 1; i <= N; i++)
		if (deg[i] % 2 == N % 2)
			cnt++;
	ans = N * (N - 1) / 2 - cnt / 2;
	printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 5：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：liyuan2023（UID 1188691）
- 发布时间：2025-09-08 21:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/srsbnais

# ARC205_B [Triangle Toggle](https://atcoder.jp/contests/arc205/tasks/arc205_b)

## 问题陈述

有一个完整的图，图中有 $n$ 个顶点，编号为 $1$ 至 $n$ 。每条边的颜色为黑色或白色。对于 $i=1,2,\ldots,m$ ，连接顶点 $U_i$ 和 $V_i$ 的边被涂成黑色，其他所有的边都被涂成白色。

您可以执行以下操作零次或多次。

- 选择满足 $1\leq a\leq b\leq c\leq N$ 的整数 $(a,b,c)$ ，并将以下三条边分别重新涂色：白色涂成黑色，黑色涂成白色。
    - 连接顶点 $a$ 和 $b$ 的边
    - 连接顶点 $b$ 和 $c$ 的边
    - 连接顶点 $a$ 和 $c$ 的边

请找出在进行适当操作时最多可以被涂成**黑色的边**的数量。

> [!NOTE]
>
> -   $3\leq n\leq 2\times 10^5$
> -   $0\leq m\leq 2\times 10^5$
> -   $1\leq U_i < V_i\leq N$
> -   $(U_i , V_i) \neq (U_j , V_j)$ $(i \neq j)$



## 思路

### **首先考虑 $m=0$ 时的最优解**

#### 1. $n$ 为奇数

当顶点数为 $n$ 时的最优解为 $f(n)$ ，则需由 $f(n)$ 推导 $f(n+2)$ 。

新加入的两个顶点与其余的 $n$ 个顶点都能构成三角形，但是**新加入的两顶点**之间的边重复计算 $n$ 次。

因为 $n$ 为奇数，所以两顶点之间的边最终为黑色，

所以最后增加的黑色边数为 $2n+1$ 。
$$
f(n+2)=f(n)+2n+1\quad(n为奇数)
$$

#### 2. $n$ 为偶数

同理：新加入的两个顶点与其余的 $n$ 个顶点都能构成三角形。

**但是**因为 $n$ 为偶数，所以两顶点之间的边经过偶数次计算后为白色，

所以增加的黑色边数为 $2n$ 。
$$
f(n+2)=f(n)+2n\quad (n为偶数)
$$
显然: $f(3)=3,f(4)=4$ 。

整理可得：
$$
f(n)=\frac{n(n-1)}{2}\quad (n为奇数)
\\
f(n)=\frac{n(n-2)}{2}\quad (n为偶数)
$$

------

### 其次考虑 $m\ne 0$ 的情况

**其实就是在 $m=0$ 时的最优解上进行修改**

**重点来了！！！**

对于 𝑛 为**奇数**来说，每一个顶点已经和剩下的 $𝑛−1$ 个顶点连接一条黑边，

所以每多一条边相连，答案就减一。

但是我们可以通过若干次操作，**把一条链式路径化简到一条边**（以下称为**极简路径**），或者**把一条环形路径化简为零**，从而把损失降到最低。



对于 𝑛 为**偶数**来说，每一个顶点已经和**剩下的 $𝑛−1$ 个顶点中的 $n-2$ 个顶点**连接一条黑边，

所以一个顶点**最多再与一个顶点**连一条黑色的边。

一条**环形路径**的每一条边对答案都有一个贡献 `+1` 或 `-1` ，

由于每个顶点已经连接 $n-2$ 条黑色边，所以贡献为 `+1` 的边会使两个顶点处于“**满载**”情况，

此时无论这两个顶点的另一条边连接到哪，这两条边的贡献都为 `-1` ，

所以每一条贡献为 `+1` 的边的两旁一定为两条贡献为 `-1` 的边，

显然，环形路径对答案的贡献一定小于等于 `0` ，所以需通过若干次操作化简为零；

一条**链式路径**的每一条边对答案的贡献规律**同上**，

可以证明总体贡献小于等于 `+1` ，

但是可以通过若干次操作获得一条贡献为 `+1` 的极简路径，

所以一条链式路径对答案的贡献**恒为 `+1`** 。



**综上所述，我们需要求出极简路径数量，并消除所有环形路径。**

## 赛时代码(AC)

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
int n,m,f[N],sum;
signed main(){
	cin>>n>>m;
	while(m--){
		int u,v;
		cin>>u>>v;
		if(f[u]==v&&f[v]==u){
			f[u]=f[v]=0;
		}//消除环
		else if(!f[u]&&!f[v]){
			f[u]=v,f[v]=u;
		}
		else if(!f[u]&&f[v]>0){
			f[u]=f[v];
			f[f[v]]=u;
			f[v]=0;
		}
		else if(!f[v]&&f[u]>0){
			f[v]=f[u];
			f[f[u]]=v;
			f[u]=0;
		}
		else{
			f[f[u]]=f[v];
			f[f[v]]=f[u];
			f[u]=0,f[v]=0;
		}
        //获取极简路径
	}
	for(int i=1;i<=n;i++){
		if(f[i]>0){
			sum++;
		}
	}
	if(n%2==0){
		cout<<n*(n-2)/2+sum/2;
	}
	else{
		cout<<n*(n-1)/2-sum/2;
	}
    //分类计算
	return 0;
}
```

**完结撒花！！！**

[我的博客](https://www.cnblogs.com/liyuan2023)

---

### 题解 6：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：wqc2011（UID 739650）
- 发布时间：2025-12-13 12:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qj2v15tr

[传送门（洛谷）](https://www.luogu.com.cn/problem/AT_arc205_b)

[传送门（AT）](https://atcoder.jp/contests/arc205/tasks/arc205_b)

提供一个不一样的思路，不过相对于题解区内其它的题解相对更劣，勿喷。
### 思路
基于一个贪心，对于一个三角形，要是它有两条白边及以上，把它翻转了一定更优（自己想想）。

那么如何实现呢？

我们可以先记录下所有顶点所连的白边数量，即入度 $to_i$，对于一个点 $i$，若它的入度大于等于 $2$，则需要操作一次，并且 $to_i - 2$，若它连出去的两条白边分别为 $(i, x)$ 和 $(i, y)$，若 $x$ 和 $y$ 之间也有一条白边，则 $to_x - 2$ 且 $to_y - 2$；否则它们的入度不变。

由于每一次操作都会至少去掉一条白边，所以时间复杂度最多为白边数量，即 $O(\frac{n \times (n - 1)}{2})$。

不过这很明显会超时，正难则反，我们可以从黑边入手，先尝试把黑边全变成白边，再把整个图翻过来即可，时间复杂度为 $O(m)$。

~~通过一些观察~~，我们得到了一个规律，设图中点数为 $n$，当 $n$ 为奇数时，我们可以把所有的便翻过来；当 $n$ 为偶数时，会剩下 $\frac{n}{2}$ 条边。我们把翻不过来的白边补上这些边即可。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#pragma GCC optimize(3)
using namespace std;
const int maxn = 200001;
const int inf = 1e9;
const int hs = 131;// 或 1331
//unsigned long long 
//cout << fixed << setprecision(3)
//cout << setw(5) << 
//continue
int to[maxn], id[maxn], len[maxn];
vector<int> v[maxn];
map<int, bool> mp[maxn];	
signed main(){
    //freopen("a.in", "r", stdin);
    //freopen("a.out", "w", stdout);
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int n, m;
    cin >> n >> m;
    long long cnt = 1ll * n * (n - 1) / 2;
    for(int i = 1;i <= m;i++){
      int x, y;
      cin >> x >> y;
      // if(gg == 217) cout << x << ' ' << y << endl'';
      to[x]++, to[y]++;
      v[x].push_back(y);
      v[y].push_back(x);
      len[x]++, len[y]++;
      mp[x][y] = 1;
      mp[y][x] = 1;
    }
    for(int i = 1;i <= n;i++){
      while(to[i] >= 2){
        int x = v[i][id[i]++];
        while(mp[i][x] == 0) x = v[i][id[i]++];
        // cout << x << endl;
        int y = v[i][id[i]++];
        // cout << y << ' ' << id[i] << endl;
        while(mp[i][y] == 0) y = v[i][id[i]++];
        // cout << x << '-' << y << endl;
        to[i] -= 2;
        if(mp[x][y] == 1){
          to[x] -= 2, to[y] -= 2;
          mp[x][y] = mp[y][x] = 0;
          mp[i][x] = mp[x][i] = 0;
          mp[i][y] = mp[y][i] = 0;
        }else{
          v[x].push_back(y);
          v[y].push_back(x);
          len[x]++, len[y]++;
          mp[x][y] = mp[y][x] = 1;
        mp[i][x] = mp[x][i] = 0;
        mp[i][y] = mp[y][i] = 0;
        }
      }
    }
    int ans = 0;
    for(int i = 1;i <= n;i++) ans += to[i];
    ans /= 2;
    // cout << gg << ' ';
    if(n % 2 == 0){
      if(ans >= n / 2) cout << cnt - (ans - (n / 2)) << endl;
      else cout << cnt - ((n / 2) - ans) << endl;
    }
    else cout << cnt - ans << endl;
    return 0;
}

```
感谢观看！

---

### 题解 7：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：LTTXiaochuan（UID 1391256）
- 发布时间：2025-09-09 13:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1rgqj8n8

**题目大意**：给定一张 $n$ 个顶点的完全图，给出黑色边，其余全为白色边，每次可以选定三个相邻顶点的三条连边进行颜色反转操作，求最多能有多少条黑边。

首先不难发现“颜色反转”这一操作不会改变每个顶点所连的黑边数量的奇偶性。如果一开始是奇则奇，是偶则偶。那么我们只需要确定我们想要的奇偶性，如果不符合则 `cnt++`。显然我们希望让所有点的奇偶性都与 $(n-1)\bmod2$ 的奇偶性相同，也就是与每个点连接的所有边的数量的奇偶性相同。于是乎，只需要记录每个点对于黑边而言的度数，然后记录有多少个点不能达到要求，再除以 $2$ 即可得到不符合要求的边数，再用总边数减去即可。

~~我绝对不会告诉你这道题我在场上想了 40min~~

示例代码：

```c++
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N=2e5+10;

int deg[N];

signed main()
{
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);

    int n,m,x,y;
    cin>>n>>m;
    for(int i=1; i<=m; i++)
    {
        cin>>x>>y;
        deg[x]++,deg[y]++;
    }

    int tar=(n-1)%2,cnt=0;
    for(int i=1; i<=n; i++) cnt+=(deg[i]%2!=tar);

    cout<<(n-1)*n/2-cnt/2;<<"\n";
    
    return 0;
}
```

---

### 题解 8：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：RainRecall（UID 761125）
- 发布时间：2025-09-08 17:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lj12sy87

总的黑边数量不好求，我们考虑从每个点连接的黑边数量角度来考虑。我们发现对一个三角形进行操作之后，一个点所连黑边数量的奇偶性是不变的，从而可以猜到一个结论：每个点所连黑边数量都可以达到与其同奇偶的可能最大值。

这个结论是正确的，我们考虑这样证明：如果有一个点所连黑边数量没有达到与其同奇偶的可能最大值，那么必定连了至少两条白边，我们考虑对该点和连的两条白边进行操作，可以发现其所连的两个点进行操作以后，所连黑边的个数不会减少，从而我们只需要一直进行这样的操作，就可以达到最理想的状态。

综上，我们只需要求出初始图的度数 $d_i$，答案即为 $\frac{n(n-1)}2-\frac{1}2\sum\limits_{i=1}^n[d_i \equiv n \pmod 2]$。

---

### 题解 9：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：Defy_HeavenS（UID 493937）
- 发布时间：2025-09-08 16:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ymffk8l7

## [B - Triangle Toggle](https://atcoder.jp/contests/arc205/tasks/arc205_b)
先考虑如果没有边提前是黑色的。

对于 $n$ 为奇数，对于每条边，我们有 $n-2$ 个三元组可以对此边操作，$n-2$ 是奇数，所以最后每条边都是黑色的。最多 $\frac{n(n-1)}{2}$ 条黑边。

对于 $n$ 为偶数，对于每个点，连着它的黑边的奇偶性和白边的奇偶性不管怎么做，都不会变。一开始所有点的白边奇偶性都是奇，而一个黑三角给一个点带来 $2$ 条黑边，也就是说一个点至少会留下一条白边，那么最少有 $\frac{n}{2}$ 条白边。最多 $\frac{n(n-1)}{2}-\frac{n}{2}$ 条黑边。

那么如果提前有黑边，我们要尽可能减少黑边数量。

对于一个黑环，每次对相邻三个黑点做操作，会消掉一个点、一条边，最后就都消完了。

对于一条黑链，每次对相邻三个黑点做操作，会消掉一个点、一条边，最后会消成一条边。

所以统计有多少黑链。

只需要统计有多少个点，与其相连的黑边数为奇数。设这个数为 $x$，那么黑链就有 $\frac{x}{2}$ 条。

所以，若 $n$ 为奇数，答案为 $\frac{n(n-1)}{2}-\frac{x}{2}$；若 $n$ 为偶数，答案为 $\frac{n(n-1)}{2}-\frac{n}{2}+\frac{x}{2}$。

```cpp
const int N=2e5+5;
int n,m;
vi g[N];

signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1,u,v;i<=m;i++){
		cin>>u>>v;
		g[u].pb(v),g[v].pb(u);
	}
	int cnt=0;
	for(int i=1;i<=n;i++){
		if(g[i].size()&1){
			cnt++;
		}
	}
	if(n&1){
		cout<<(LL)n*(n-1)/2-cnt/2;
	}else{
		cout<<(LL)n*(n-1)/2-n/2+cnt/2;
	}
	return 0;
}
```

---

### 题解 10：[AT_arc205_b] [ARC205B] Triangle Toggle 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-03-22 13:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y0c81jjg

首先把图反转，变成求最小边数。

注意到一次操作不会改变节点度数奇偶性，于是得到理论下界 $\frac 12\sum d_i\bmod 2$，其中 $d$ 是度数。

下面构造一个方案来达到这个下界。对于一个点 $u$，每次将 $u$ 与其相连的两个点做一次操作，最终 $u$ 会与 $d_u\bmod 2$ 条边相连。对每个点都做这样的行为，最终会得到若干条互不相连的边，这些边的数量达到了下界。

:::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
using namespace std;
typedef long long ll;
const ll maxn=200007;
ll n,m,d[maxn];
int main(void){
    //freopen("data.in","r",stdin);
    //freopen("data.out","w",stdout);
    ios::sync_with_stdio(0);
    cin>>n>>m;
    for(ll i=1,u,v;i<=m;i++) cin>>u>>v,d[u]--,d[v]--;
    ll ans=n*(n-1);
    for(ll i=1;i<=n;i++) ans-=((d[i]+n-1)&1);
    cout<<ans/2<<"\n";
    return 0;
}
```
:::

---

### 题解 11：题解：AT_arc205_b [ARC205B] Triangle Toggle

- 作者：CR3mPAG（UID 1034238）
- 发布时间：2025-09-08 16:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4rbyfuc0

### 思路
重点在于发现每次操作之后与某个点相连的白边数量的奇偶性是不会变化的。由于每两条白边都可以通过构造抵消，所以只有白边度数为奇数的点会对答案有贡献。需要注意的是一个边对于整个图来说会被算两遍，所以最终答案为**整个图的边数减去白边数的差的一半**。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
int n,m,d[N];
signed main() 
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	while(m--)
	{
		int u,v;
		cin>>u>>v;
		d[u]++;
		d[v]++;
	}
	int c=(n-1)%2;
	int k=0;
	for(int i=1;i<=n;i++) 
	{
		int p=d[i]%2;
		int q=(c+p)%2;   
		k+=q;
	}
	int ans=n*(n-1)/2-(k/2);
	cout<<ans;
	return 0;
}
```

---

### 题解 12：ARC205B 题解

- 作者：Gapple（UID 481437）
- 发布时间：2025-09-07 13:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfz1xkwu

先做一个转化，把黑边看作连了边，白边看做没连边。

我们考虑每个点的度数。

注意到，操作只能让度数 $\pm 2$ 或不变，那么度数的奇偶性一定不变。那么一定存在一个操作序列，让每个点的度数都是同奇偶的最大值。

那么边数就是把最大度数加起来再除以 $2$。

时间复杂度：$O(N + M)$。[代码](https://atcoder.jp/contests/arc205/submissions/69093834)。

---

### 题解 13：题解：AT_arc205_b

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-09-07 14:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n65pz43d

简单结论题。

你会发现如果想要尽可能地 $i$ 连出去的边变成黑色。那么是一个奇偶问题。

当你要把 $(i,x)$ 和 $(i,y)$ 黑的话，那么对三元组 $(i,x,y)$ 操作，这个时候 $x$ 和 $y$ 必定成对出现。

所以设 $d_i$ 为 $i$ 连了 $d_i$ 个边。

所以可以的得到答案为 $\sum_{i=1}^n n-1-(n-1-d_i) \bmod 2$。

```cpp
int n,m;
int d[N];
void solve(){
    cin >> n >> m;
    For(i,1,m) {
        int u,v;cin >> u >> v;
        d[u] ++ ,d[v] ++ ;
    }int cnt=0;
    For(i,1,n){
        cnt += (n-1-(n-1-d[i])%2);
    }cout << cnt/2;
}
```

---

