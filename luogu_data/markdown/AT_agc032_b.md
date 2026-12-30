# AT_agc032_b [AGC032B] Balanced Neighbors

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc032_b

## 题目描述

给定整数 $N$，构造一个从 $1$ 到 $N$ 编号的 $N$ 个节点的无向图，使得：

- 该图不含有重边和自环，并且是连通的。
- 每个节点的所有邻接节点的编号之和相同。

可以证明这样的图一定存在。

## 输入格式

一行一个整数 $N$。

## 输出格式

第一行一个整数 $M$，表示构造出的图的边数。

接下来 $M$ 行，每行两个整数 $a_i,b_i$，表示第 $i$ 条边的两个端点。

如果有多种可能的构造，输出其中的任意一种即可。

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
2
1 3
2 3
```

## 提示

$3 \leq N \leq 100$。

【样例解释】

对于所有节点，其邻接节点的编号之和均为 $3$。

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT4517 [AGC032B] Balanced Neighbors

- 作者：约瑟夫用脑玩（UID 158948）
- 发布时间：2021-08-11 12:13
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/e7sr583t

请求修改翻译：“边数尽可能少且为连通图”改为“简单连通图”

其他题解都什么玩意看不懂。

考虑生成一个图满足以下条件：

- 不连通
- 存在某个整数 $S$，对于任意的顶点，**该顶点**与该顶点邻接的顶点的编号的值的和为 $S$。

显然这个图的补图满足：

- 连通图
- 存在某个整数 $S$，对于任意的顶点，与该顶点邻接的顶点的编号的值的和为 $S$。

于是我们构造这样一个图输出其补图即可。

随手构造一下：

- $n$ 为奇数，连边 $(1,n-1),(2,n-2),\dots$，每个顶点及邻点的编号和为 $n$。
- $n$ 为偶数，连边 $(1,n),(2,n-1),\dots$，每个顶点及邻点的编号和为 $n+1$。

轻度压行代码：

```
int i,j,k=(n=read())&1;k=!k+n;writenum((n*(n-1)>>1)-(n>>1),10);
for(i=1;i<=n;i++)for(j=i+1;j<=n;j++)if((i+j)^k)writenum(i,32),writenum(j,10);
```

---

### 题解 2：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：starowo（UID 1253524）
- 发布时间：2026-05-15 22:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/f8nql4c8

### 前言

这个大聪明题解写完了之后没保存点击了刷新，望周知。

### 思路

注意到正着做不好做，那么正难则反。

反着做就是连一个完全图，然后在上面扣掉一部分。完全图中每个点的所有邻接节点的编号之和（以下简称邻接和）为 $\frac{n(n-1)}{2}-i$。

对于 $n$ 为奇数的情况，可以把除点 $n$ 外的所有点 $i$ 与点 $n-i$ 断开连接，此时每个点的邻接和为 $\frac{n(n-1)}{2}-n$，为常数。

对于 $n$ 为偶数的情况，可以把所有点 $i$ 与点 $n-i+1$ 断开连接，此时每个点的邻接和为 $\frac{n(n-1)}{2}-n-1$，为常数。

边数就是 $\frac{n(n-1)}{2}-\lfloor\frac{n}{2}\rfloor$。

上代码。

### code

氢度压行，能看就行。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
int main(){
	cin>>n;
	cout<<n*(n-1)/2-n/2<<endl;
	if(n&1){for(int i=1;i<n;i++) for(int j=i+1;j<=n;j++) if(j!=n-i) cout<<i<<' '<<j<<endl;}
	else for(int i=1;i<n;i++) for(int j=i+1;j<=n;j++) if(j!=n-i+1) cout<<i<<' '<<j<<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-12 18:07
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2kdf8r08

给出一个边数 $O(n)$ 的做法。同时也是 $O(n)$ 复杂度。

考虑拆分 $S=\{1,2,\cdots,n\}$ 为若干个和相等的集合。

对于 $2\nmid n$，$\{1,n-1\},\{2,n-2\},\cdots$ 即可。

对于 $2\mid n$，$\{1,n\},\{2,n-1\},\cdots$ 即可。

定义 $T_1\to T_2$，表示对于 $i\in T_1,j\in T_2$，连接 $(i,j)$。

那么连接成环即可。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
vector<pair<int,int>> edge;
vector<vector<int>> sets;
void connect(vector<int> a,vector<int> b){
    for(auto i:a){
        for(auto j:b){
            edge.push_back({i,j});
        }
    }
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int n;
    cin>>n;
    if(n&1){
        for(int i=1;i<=n;i++){
            if(i<n-i)sets.push_back({i,n-i});
        }
        sets.push_back({n});
    }
    else{
        for(int i=1;i<=n;i++){
            if(i<n-i+1)sets.push_back({i,n-i+1});
        }
    }
    for(int i=1;i<sets.size();i++)connect(sets[i-1],sets[i]);
    if(sets.size()>2)connect(sets.back(),sets[0]);
    cout<<edge.size()<<endl;
    for(auto [x,y]:edge){
        cout<<x<<' '<<y<<endl;
    }
    return 0;
}
```

---

### 题解 4：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：ycy1124（UID 1199534）
- 发布时间：2025-02-14 15:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1ubwbc6l

### 题意
给出一个数 $n$。试构造出一个简单无向图使得每个点连接的点的编号和相等。
### 思路
尝试反着来，首先连出一张完全图。编号为 $i$ 的点连的编号和等于 $\frac{n\times(n-1)}{2}-i$，并且编号为 $n$ 的点所连的编号和最小。我们设点 $i$ 所连的点的编号和等于 $w_i$。我们考虑将所有的 $w_i$ 变成 $w_n$。发现 $w_1-w_n=n-1$ 并且 $w_{n-1}-w_n=1$，于是只需要将点 $1$ 和点 $n-1$ 断开即可使这两个点满足。我们不妨大胆猜测，只需要将两个点的编号相加的和为 $n$ 的点断开即可。但是 $n$ 是偶数时 $\frac{n}{2}$ 自己不能连自己，于是在 $n$ 是偶数时断开编号的和为 $n+1$ 的两个点。

证明：此时 $w_i$ 与 $w_n$ 的差为 $n-i$，$w_{n-i}$ 与 $w_n$ 的差为 $i$，显然只需要将这些点两两配对断开他们之间的边即可满足条件。但是偶数时断开 $1$ 和 $n$ 为什么满足呢？我们可以先假设一个 $n+1$ 的点给他们所有点连上一条边，我们发现此时就变成 $n+1$ 为奇数的情况了，这些点的 $w_i$ 都等于 $w_{n+1}$，然后将这个点 $n+1$ 去掉，每个 $w_i$ 减去 $n+1$ 还是全部相等。
### 代码
代码很短，请勿抄袭。
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    cout<<n*(n-1)/2-n/2<<'\n';
    for(int i=1;i<=n;i++){
        for(int j=i+1;j<=n;j++){
            if(i+j!=n+(n%2==0?1:0)){
                cout<<i<<' '<<j<<'\n';
            }
        }
    }
    return 0;
}
```
[AC 记录](https://www.luogu.com.cn/record/202980918)。

---

### 题解 5：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：Brute_Force（UID 995899）
- 发布时间：2026-10-04 21:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z6jbwj9n

很有意思，说一下我的思路。

首先我们先想办法把这题转换为一个数学问题，从而减少点与点之间的依赖所诞生的麻烦。于是考虑先建出一个完全图，然后再删边。我们计算出每个点此时相邻点的编号之和，**记作这个点的权值**。发现删边其实就对应了把这两个点的权值减去另一个点的编号。接下来我们手玩几个小数据点：

对于 $n = 4$ 的情况。权值分别为 $9,8,7,6$。删去 $(1,4),(2,3)$ 这两条边就能发现权值变为了 $5,5,5,5$。

对于 $n = 5$ 的情况。权值分别为 $14,13,12,11,10$。删去 $(1,4),(2,3)$ 这两条边就能发现权值变为了 $10,10,10,10,10$。

不难发现，我们可以按 $n$ 的奇偶性分类讨论：
+ $n$ 为奇数。对于每个满足 $1 \le x \le \lfloor \frac{n}{2} \rfloor$ 的 $x$，把 $(x,n - x)$ 这条边删去。
+ $n$ 为偶数。对于每个满足 $1 \le x \le \frac{n}{2}$ 的 $x$，把 $(x,n - x + 1)$ 这条边删去。

于是这道题就做完了。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 105;
int n, m;
vector <pair <int, int> > ans;
int main () {
	ios :: sync_with_stdio (0);
	cin.tie (0), cout.tie (0);
	cin >> n; m = n;
	if (n & 1) m--;
	for (int i = 1; i <= m; i++)
		for (int j = i + 1; j <= m; j++)
			if (i + j != m + 1) ans.push_back ({i, j});
	if (n & 1) for (int i = 1; i < n; i++)
		ans.push_back ({i, n});
	cout << ans.size () << '\n';
	for (auto [u, v] : ans)
		cout << u << ' ' << v << '\n';
	return 0;
}
```

---

### 题解 6：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：koukou（UID 1025097）
- 发布时间：2026-09-10 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u7pijp77

来蹭一篇题解。

考虑按照异邻或居那个题一样的思路来构造，将 $n$ 个点分为若干个集合，集合之间互相连边，集合内部都不连边。那么如果一个集合内部所有编号和为 $sum$，则集合内所有点的邻节点编号和都为 $\frac{n\times(n+1)}2-sum$，也就是说我们只需要所有的 $sum$ 均相同即可。

分类讨论。对于 $n\bmod2=0$，直接首尾配对，那么 $sum=n+1$，对于 $n\bmod2=1$，把 $n$ 单独拎出来，然后首尾配对，则 $sum=n$。

:::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 1e2 + 5;
int n;
vector<pair<int, int>> edges;
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
	cin >> n;
    for(int i = 1; i <= n; i++)
    {
        for(int j = i + 1; j <= n; j++)
        {
            if(i + j != n + !(n & 1)) edges.push_back({i, j});
        }
    }
    cout << edges.size() << "\n";
    for(auto [u, v] : edges) cout << u << " " << v << "\n";
    return 0;
}
```
:::

做完这个题可以去做一下 [P14662 异邻或居](https://www.luogu.com.cn/problem/P14662)，更好玩。

---

### 题解 7：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：xxxalq（UID 322437）
- 发布时间：2026-09-22 11:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qiyhre0a

[AtCoder 题目链接](https://atcoder.jp/contests/agc032/tasks/agc032_b) & [洛谷题目链接](https://www.luogu.com.cn/problem/AT_agc032_b)

我们设节点 $i$ 的相邻节点编号之和为 $a_i$。

$n=3$ 的情况题目已经给出就是样例。

先看 $n=4$，有一种构造是 $1-2,2-4,4-3,3-1$，这样每个点 $a_i$ 就都是 $5$。

然后是 $n=5$，顺着 $n=4$ 应该可以先构造出以下这种半成品的图

![](https://lvj-img.tboj.cn/img.zshfoj.com/b2ecacbbce96f1880d4fe1ec6b6cb7df810e462a59f566da356eed0a73446c1e.png)

此时我们发现除了 $5$ 本身之外其它所有节点的 $a_i$ 都是 $5$，而 $a_5=10$，我们尝试让其它节点的 $a_i$ 也变成 $10$，只需要对于每个点再连接一些编号和为 $5$ 的点即可，并且不能再次连接 $5$。发现 $1,4$ 可以连 $2,3$，而 $2,3$ 可以连接 $1,4$。

我们其实在把 $n$ 个点分成 $k$ 组使得每组的编号之和都相等，然后在组和组之间都进行连边，组内不连边。这就是这道题的构造方法。

为了方便，当 $n$ 是奇数时，我们规定每组的编号和为 $n$，偶数时则为 $n+1$，这样是比较好构造的。

时间复杂度和构造边数都是 $O(n^2)$。

```cpp
//code by xxxalq
#include<bits/stdc++.h>
#define ll long long
using namespace std;

const int maxn=103;

int read(){
    int x=0,f=1,ch=getchar();
    while(ch<48||ch>57){
        if(ch==45){
            f=-1;
        }
        ch=getchar();
    }
    while(ch>=48&&ch<=57){
        x=(x<<3)+(x<<1)+(ch^48);
        ch=getchar();
    }
    return x*f;
}

int n;

int main(){
    n=read();
    if(n&1){
        cout<<(n-1)/2*(n-1)<<'\n';
        for(int i=1;i<=n;i++){
            for(int j=i+1;j<=n;j++){
                if(i+j!=n){
                    cout<<i<<' '<<j<<'\n';
                }
            }
        }
    }else{
        cout<<n/2*(n-2)<<'\n';
        for(int i=1;i<=n;i++){
            for(int j=i+1;j<=n;j++){
                if(i+j!=n+1){
                    cout<<i<<' '<<j<<'\n';
                }
            }
        }
    }
    return 0;
}
```

---

### 题解 8：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-09 08:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fzc6aa32

> 对于无向简单连通图 $G=(V,E)$，设
>
> $$
> f(u)=\sum_{(u,v) \in E} v
> $$
>
> 给定正整数 $n$，要求构造一个无向简单连通图 $G=(V,E)$，使得 $V=\{1,2,3,\cdots,n\}$ 且 $f(u)$ 全相等。
>
> $3 \le n \le 100$，2 秒，1024 MB。

其实不一定要从补图的角度出发。考虑分组构造：将 $1 \sim n$ 的顶点分为若干组，不同组之间互相连边，同组之间不连边。

由于 $\sum \limits_{i=1}^n i=\frac{n(n+1)}{2}$，只要每组内部的和相同，设为 $C$，则 $f(u)$ 恒等于 $\frac{n(n+1)}{2}-C$。接下来随便写构造：

- 若 $n$ 为偶数：分组 $\{1,n\}, \{2,n-1\},\cdots$，每组之和 $n+1$；
- 若 $n$ 为奇数：分组 $\{n\},\{1,n-1\},\{2,n-2\},\cdots$，每组之和 $n$。

模拟即可，复杂度 $O(n^2)$。

```cpp line-numbers
int n;
void _main() {
    cin >> n;
    vector<vector<int>> vec;
    if (n & 1) {
        vec.push_back({n});
        for (int i = 1; i <= n / 2; i++) vec.push_back({i, n - i});
    } else {
        for (int i = 1; i <= n / 2; i++) vec.push_back({i, n - i + 1});
    }
    vector<pair<int, int>> e;
    for (int i = 0; i < (int)vec.size(); i++) 
        for (int u : vec[i]) 
            for (int j = i + 1; j < (int)vec.size(); j++)  
                for (int v : vec[j]) e.emplace_back(u, v); 
    cout << e.size() << '\n';
    for (auto i : e) cout << i << '\n';
} 
```

---

### 题解 9：题解：AT_agc032_b [AGC032B] Balanced Neighbors

- 作者：Shing03（UID 1376035）
- 发布时间：2025-10-06 02:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ytu0m5mj

这是一篇作为补充的题解。

首先，做法是正难则反的构造补图，详细可以看第一篇题解。那么我解释一下我们构造正的图的两个条件是如何产生的。

- 不连通

这个简单，题目要求连通，那么我们构造的图就要不连通，这样补图才能连通。

- 节点编号加上节点邻接的编号为定值

可以发现，做到了这一点之后生成补图，对于每个节点它的邻接总值就是所有节点编号和减去这个定值。定值减定值仍然是定值。

至于为什么要加上节点编号本身，是因为你压根就构造不出来一个不连通的，而且邻接节点编号和一定的图。不信你可以自己试试。

代码放一下。

```cpp
#include <bits/stdc++.h>
#define rep(i, a, b) for(register int i = a; i <= b; ++i)
using namespace std;
constexpr int N = 105;
int n, dir[N][N];
int main() {
	cin >> n;
	cout << (n * (n - 1) >> 1) - (n >> 1) << '\n';
	if(n & 1) {
		rep(i, 1, n >> 1) {
			dir[i][n - i] = dir[n - i][i] = 1;
		}
		rep(i, 1, n) {
			rep(j, i + 1, n) {
				if(!dir[i][j]) {
					cout << i << ' ' << j << '\n';
				}
			}
		}
	}
	else {
		rep(i, 1, n >> 1) {
			dir[i][n - i + 1] = dir[n - i][i] = 1;
		}	
		rep(i, 1, n) {
			rep(j, i + 1, n) {
				if(!dir[i][j]) {
					cout << i << ' ' << j << '\n';
				}
			}
		}
	}	
	return 0;
}
```

---

