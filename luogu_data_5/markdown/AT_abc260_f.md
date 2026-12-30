# AT_abc260_f [ABC260F] Find 4-cycle

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc260_f

## 题目描述

有一个包含 $S+T$ 个顶点、$M$ 条边的简单无向图 $G$。顶点编号为 $1$ 到 $S+T$，边编号为 $1$ 到 $M$。第 $i$ 条边连接顶点 $u_i$ 和顶点 $v_i$。

此外，顶点集合 $V_1 = \lbrace 1, 2, \dots, S \rbrace$ 和 $V_2 = \lbrace S+1, S+2, \dots, S+T \rbrace$ 都是独立集。

长度为 $4$ 的环称为 4-cycle。  
如果 $G$ 包含 4-cycle，请任选一个 4-cycle，并输出该环中包含的顶点编号（顺序不限）。  
如果 $G$ 不包含 4-cycle，请输出 `-1`。

独立集的定义：图 $G$ 的独立集是指 $G$ 中由若干顶点组成的集合 $V'$，满足 $V'$ 中任意两个顶点之间都没有边相连。

## 输入格式

输入按以下格式从标准输入读入。

> $S$ $T$ $M$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_M$ $v_M$

## 输出格式

如果 $G$ 包含 4-cycle，请任选一个 4-cycle，并输出该环中包含的 $4$ 个不同顶点的编号（顺序不限）。  
如果 $G$ 不包含 4-cycle，请输出 `-1`。

## 样例

### 样例输入 #1

```text
2 3 5
1 3
1 4
1 5
2 4
2 5
```

### 样例输出 #1

```text
1 2 4 5
```

### 样例输入 #2

```text
3 2 4
1 4
1 5
2 5
3 5
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4 5 9
3 5
1 8
3 7
1 9
4 6
2 7
4 8
1 7
2 9
```

### 样例输出 #3

```text
1 7 2 9
```

## 提示

## 限制条件

- $2 \leq S \leq 3 \times 10^5$
- $2 \leq T \leq 3000$
- $4 \leq M \leq \min(S \times T, 3 \times 10^5)$
- $1 \leq u_i \leq S$
- $S+1 \leq v_i \leq S+T$
- 如果 $i \neq j$，则 $(u_i, v_i) \neq (u_j, v_j)$
- 输入的所有值均为整数

## 样例解释 1

由于顶点 $1$ 和 $4$、$4$ 和 $2$、$2$ 和 $5$、$5$ 和 $1$ 之间都有边，因此顶点 $1, 2, 4, 5$ 构成一个 4-cycle。所以输出 $1, 2, 4, 5$ 即可。顶点输出顺序不限，除了样例输出之外，例如 `2 5 1 4` 这样的输出也是正确答案。

## 样例解释 2

也存在 $G$ 不包含 4-cycle 的输入。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：这踏马2000

- 作者：StеlІаwіnD（UID 222865）
- 发布时间：2024-01-27 22:40
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/kary1j1k

不知道为啥其他题解我都看不懂。可能是我太菜了。

设 $f_{i,j}=k$ 表示左部点 $k$ 与右部点 $i$ 和 $j$ 均有连边。对于每个左部点，$O(n^2)$ 枚举其出边形成的点对 $i,j$。如果 $f_{i,j}$ 不为 0，那么已经找到解。否则更新 $f_{i,j}$。

由于每对点 $i,j$ 只会被做到一次，所以时间复杂度 $O(T^2)$。

---

### 题解 2：题解：AT_abc260_f [ABC260F] Find 4-cycle

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-06-19 14:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rwlqdlzw

虽说 *1995，但码量跟橙题差不多。

注意到这是个二分图，所以枚举 $V_1$ 的一个点 $x$，暴力枚举这个点连向的两个 $V_2$ 的点 $y_1,y_2$，即 $(x,y_1)$ 和 $(x,y_2)$ 之间都有边。那么 $y_1,y_2$ 为定值时，我们只要找到这样的两个 $x$ 即可。

显然对于上面操作弄一个计数数组 $c$，并令 $c_{y_1,y_2}\gets x$。那么找到第二个 $x$ 时，$c_{y_1,y_2}$ 就是第一个 $x$。

时间复杂度 $O(T^2)$，因为 $(y_1,y_2)$ 只会被搜一次。

:::success[Code]

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int s, t, m;
vector <int> f[300010];
int c[3010][3010];

int main() {
	scanf("%d%d%d", &s, &t, &m);
	for (int u, v ; m-- ; ) {
		scanf("%d%d", &u, &v);
		f[u].push_back(v - s);
	}
	for (int i = 1 ; i <= s ; i++) {
		int l = f[i].size();
		sort(f[i].begin(), f[i].end());		// 防止 (y1, y2) 和 (y2, y1) 被认成不同的东西 
		for (int u = 0 ; u < l ; u++)
			for (int v = u + 1 ; v < l ; v++)
				if (c[f[i][u]][f[i][v]]) {
					cout << i << " " << f[i][u] + s << " " << f[i][v] + s << " " << c[f[i][u]][f[i][v]] << endl;
					return 0;
				} else c[f[i][u]][f[i][v]] = i;
	}
	puts("-1");
	return 0;
}
```
:::

---

### 题解 3：题解：AT_abc260_f [ABC260F] Find 4-cycle

- 作者：Take_A_Single_6（UID 305895）
- 发布时间：2024-10-09 10:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qpg8ztqg

有趣的一道水题。  
题目要求二分图上的一个四元环，观察数据范围，发现 $S$ 很大，$T$ 较小，考虑设计一个 $O(T^2)$ 的做法。  
思考一下，二分图上的四元环一定是一个“八字形”的环，也就是 $s_1 \to t_1 \to s_2 \to t_2 \to s_1$。我们可以把 $s_x$ 看作一个“中转点”连接 $t_1$ 和 $t_2$，如果恰巧两个中转点连接了相同的 $t_1 t_2$，就可以构成一个四元环。  
所以我们直接枚举中转点 $s_i$，如果两个点已经有过中转点了，输出四元环终止程序。  
为什么这样做复杂度是对的？显然 $T$ 中最多只有 $\frac{T(T-1)}{2}$ 个点对，如果遍历了超过 $\frac{T(T-1)}{2}$ 个点对，必然会有重复，这时终止程序，复杂度显然正确。  
代码如下，注意细节：
```cpp
#include<bits/stdc++.h>
#define int long long
#define db double
#define maxn 1000005
#define mod 998244353
#define fir first
#define sec second
#define pr pair<int,int>
#define mk make_pair
#define inf 10000000000000000
using namespace std;
inline int read()
{
    int SS=0,WW=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
	{
        if(ch=='-')WW=-1;
        ch = getchar();
    }
    while(ch>='0'&&ch<='9')
	{
        SS=(SS<<1)+(SS<<3)+(ch^48);
        ch=getchar();
    }
    return SS*WW;
}
inline void write(int XX)
{
    if(XX<0)putchar('-'),XX=-XX;
    if(XX>9)write(XX/10);
    putchar(XX% 10 + '0');
}
int n1,n2,m;
vector<int>e[maxn];
int p[3005][3005];
signed main()
{
	int x,y;
	n1=read(),n2=read(),m=read();
	for(int i=1;i<=m;i++)x=read(),y=read(),e[x].push_back(y),e[y].push_back(x);
	for(int i=1;i<=n1;i++)
	{
		for(int j=0;j<e[i].size();j++)
		{
			for(int k=j+1;k<e[i].size();k++)
			{
				int vj=e[i][j]-n1,vk=e[i][k]-n1;//注意编号
				if(vj>vk)swap(vj,vk);//无向边
				if(!p[vj][vk])p[vj][vk]=i;
				else write(vj+n1),putchar(' '),write(vk+n1),putchar(' '),
				write(p[vj][vk]),putchar(' '),write(i),exit(0);//及时终止程序
			}
		}
	}
	puts("-1");
	return 0;
}
```

---

### 题解 4：题解：AT_abc260_f [ABC260F] Find 4-cycle

- 作者：bilibili_bozi（UID 1045470）
- 发布时间：2026-12-07 20:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ne77t6dx

# 题解：AT_abc260_f [ABC260F] Find 4-cycle
## 前言
这个题目有两个思路我使用的是比较人机的模板做法。
## 思路
直接不管二分图，当作正常的来。

然后我们想到一个 $4$ 元环模板，就是枚举某个节点 $a$ 出发经过 $v$ 到 $b$ 有哪些 $(a,v,b)$。然后任意两对在无向图里面都可以是四元环。

然后直接暴力这样枚举再加上一些优化。

我们定义排名为按照度数为第一关键字，编号为第二关键字排序过后的下标。

然后我们钦定 $v$ 的排名小于 $a$ 的排名。然后其实就好了。但是我们为了去重可以要求 $b$ 排名也小于 $a$。

先不管为什么这样排名，至少按照这样的规则是不重不漏的。

然后一个神奇的事情就是这样枚举是 $m \sqrt m$ 的。

我们简单证明一下，考虑反着看 $k$ 被枚举到的次数就是到他的次数。每一个 $b$ 的和就是 $m$ 然后对于每一个 $v$ 到他的 $a$ 可以看作是所有 $a$ 比他排名小并且有边的这样的对数。我们可以在符合排名更小的情况下预处理建立 $a$ 到 $v$ 的单向边。然后实际上这里块就是节点的这种边的出度。我们分类讨论到达 $v$ 的边数，就是反边，简称根号分治。

- 某节点出度小于 $\sqrt m$，所以出度就小于 $\sqrt m$。
- 某节点出度大于 $\sqrt m$，我们发现这个时候 $a$ 一定度数大于当前节点。很显然的度数大于 $\sqrt m$ 的节点必然不到 $\sqrt m$ 也就是说单向边的出度不会超过 $\sqrt m$。

合计 $m \sqrt m$。然后就可以过了。

## 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
int n1,n2,n,m,d[400005],vis[400005],s[400005];
vector<int> v1[400005];
vector<int> v2[400005];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n1>>n2>>m;
	n=n1+n2;//不管了
	for(int i=0,a,b;i<m;i++){
		cin>>a>>b;
		d[a]++;d[b]++;//度数记录
		v2[a].push_back(b);//双向边走b的时候用
		v2[b].push_back(a);
	}
	for(int i=1;i<=n;i++){
		for(int k:v2[i]){//建立单向
			int a=i,b=k;
			if((d[a]==d[b]&&a<b)||d[a]<d[b])continue;//防止重复continue保证刚好顺序对
			v1[a].push_back(b);//建立
		}
	}
	for(int i=1;i<=n;i++){
		for(int j:v1[i]){
			for(int k:v2[j]){
				if(d[k]>d[i]||(d[k]==d[i]&&k>=i))continue;//保证b<i
				if(vis[k]==i){
					cout<<i<<" "<<s[k]<<" "<<k<<" "<<j;//输出
					exit(0);
				}
				vis[k]=i;//直接保存
				s[k]=j;
			}
		}
	}
	cout<<-1;
	return 0;
}
```

---

### 题解 5：疯狂的人民商场

- 作者：Loop1st（UID 766517）
- 发布时间：2025-12-11 20:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hzsua4po

二分图基础练习题。

对于右边的点对 $(i, j)$，我们发现只要左边存在两个点 $u, v$ 使得 $u, v$ 与 $(i, j)$ 都有边即可，这显然也是必要条件。

对于一个左边的点 $u$，枚举其连向的点对 $(i, j)$，如果在这之前已经存在一个点 $v$ 与 $(i, j)$ 都有边了，那就有解了。

时间复杂度证明的话，每个 $(i, j)$ 最多被更新两次，所以是 $\mathcal{O}(T^2)$ 的。

~~~cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
// typedef __int128 i128;
typedef pair<int, int> pii;
const int N = 3e5 + 10, mod = 998244353;
template<typename T>
void dbg(const T &t) { cout << t << endl; }
template<typename Type, typename... Types>
void dbg(const Type& arg, const Types&... args) {
    cout << arg << ' ';
    dbg(args...);
}
namespace Loop1st {
int n, m, tot, f[3010][3010];
vector<int>e[N];
void main() {
    cin >> n >> m >> tot;
    for (int i = 1, u, v; i <= tot; i++) {
        cin >> u >> v;
        e[u].push_back(v);
    }
    for (int u = 1; u <= n; u++) {
        for (int i : e[u]) {
            for (int j : e[u]) if (i != j) {
                if (f[i - n][j - n]) {
                    cout << i << ' ' << u << ' ' << j << ' ' << f[i - n][j - n] << '\n';
                    return ;
                } else f[i - n][j - n] = u;
            }
        }
    }
    cout << "-1\n";
}

}
int main() {
    // freopen("data.in", "r", stdin);
    // freopen("data.out", "w", stdout);
    ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
    Loop1st::main();
    return 0;
}
~~~

---

### 题解 6：AT_abc260_f 的题解

- 作者：max666dong123（UID 820601）
- 发布时间：2023-05-09 18:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/coihgxy4

## 题意

在一个形如下二分图 $G$ 中：![](https://cdn.luogu.com.cn/upload/image_hosting/nx67r9xw.png)

其中顶点集 $U$ 中的顶点数为 $S$，$V$ 的顶点数为 $T$，总边数为 $M$，第 $i$ 条边连接 $u_i$ 和 $v_i$，请找出上图中任意长
为 $4$ 的环。如果没有，输出``-1``。

## 思路

我们定义 $g_{a,b}=i$ 表示点 $a,b$ 中有公共顶点 $i$，我们可以发现 $g_{a,b}=i$ 的时候如果满足 $g_{a,b}=j$，那么 $i,j,a,b$ 一定可以组成一个长度为 $4$ 的环，输出就行了。

## 代码

```cpp
#include<bits/stdc++.h>
#define IOS ios::sync_with_stdio(0);cin.tie(0);cout.tie(0)
using namespace std;
const int N=3e3+10,M=3e5+10;
int n,m,k;
vector<int>s[M];
int g[N][N];
signed main(){
	IOS;
	cin>>n>>m>>k;
	for(int i=1;i<=k;i++){
		int a,b;
		cin>>a>>b;
		s[a].push_back(b-n);
	}
	for(int i=1;i<=n;i++){
		for(int x=0;x<s[i].size();x++){
			for(int y=0;y<s[i].size();y++){
				if(x==y)continue;
				int a=s[i][x],b=s[i][y];
				if(g[a][b]!=0){
					cout<<g[a][b]<<" "<<a+n<<" "<<i<<" "<<b+n<<endl;
					return 0;
				}
				g[a][b]=i;
			}
		}
	}
	cout<<"-1"<<endl;
	return 0;
}
```

---

### 题解 7：题解：AT_abc260_f [ABC260F] Find 4-cycle

- 作者：潘德理2010（UID 572133）
- 发布时间：2025-11-04 10:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/56s05luf

一篇不同的做法，可能具有一定参考价值。

自认为讲的比较清楚。

下面分析复杂度时，默认左部点数和边数同阶。

## 题意

一个二分图，有 $s$ 个左部点，$t$ 个右部点，找到一个四元环并输出。$s\le 3\times 10^5,t\le 3000,m\le 3\times 10^5$。

## 做法

观察到，一个四元环必然有两个左部点，两个右部点。发现右部点的数量只有至多 $3000$ 个，可以想到枚举这两个右部点。然后我们需要对每个右部点对 $(i,j)$，求出能否找出两个左部点，与这两个右部点成环。

一次找两个左部点好像有点麻烦，我们一个一个的找。为了防止两次找到相同的左部点，我们将每个左部点随机染成 $0,1$ 两种颜色之一，并强制要求答案中的两个左部点颜色必须不同（这样可能会漏掉一些情况，所以我们需要将这个算法执行多次）。我们将两种颜色的左部点分开考虑，计算每种颜色时仅考虑该颜色的左部点。问题就转化为了：

一个二分图，有 $s'$ 个左部点，$t$ 个右部点，对于每个右部点对 $(i,j)$ 求出，是否存在一个左部点 $x$，使得存在边 $(x,i)$ 以及边 $(x,j)$（在下文中，如果存在，则记为满足条件）。

经过一段时间的思考，似乎想不到复杂度低于 $O(s\times t)$ 的做法。此时我们考虑 bitset：

对每个左部点 $i$ 预处理出一个长度为 $3000$ 的 bitset 记录它连接的右部点，记为 $r_i$。再对每个右部点 $j$ 开一个长度为 $3000$ 的 bitset，用于求出点 $j$ 与哪些右部点组成的右部点对满足条件，记为 $g_j$。对于每条连接左部点 $i$ 和右部点 $j$ 的边，我们令 $g_j\gets g_j\cup r_i$，表示 $j$ 可以通过 $i$ 到达 $r_i$ 中的点。最后，若 $g_{i,j}=1$ 则说明 $(i,j)$ 满足条件，否则不满足。若一个右部点对 $(i,j)$ 在两种颜色中都满足条件，那么 $(i,j)$ 就是一组合法解的两个右部点。然后找到两个左部点即可。

:::info[时间复杂度，以及一些其它说明]
以上算法执行一轮的时间复杂度为 $O(\frac{s\times t}{\omega})$。在随机染色的情况下，若存在解，则每轮有 $\frac{1}{2}$ 的概率求出。代码中执行了 $16$ 次，可以通过（[AC 记录](https://atcoder.jp/contests/abc260/submissions/70674920)）。如果比赛时无法精确衡量时间，可以进行卡时，即重复执行以上算法并在时间即将超限时输出无解并退出程序。

另外，染色时可以用二进制染色代替随机染色：将算法执行 $\log s$ 轮，第 $i$ 轮时，将编号的二进制下第 $i$ 位为 $1$ 的点染为颜色 $1$，第 $i$ 位为 $0$ 的点染为颜色 $0$。由于两个不同的编号在二进制下必有至少一位不同，所以这样在有解时必定能求出。复杂度为 $O(\frac{s\times t\times \log s}{\omega})$。遗憾的是，这会在本题 TLE。
:::

```cpp
#include<bits/stdc++.h>
using namespace std;
int s,t,m;
vector<int> e[303030];
int col[303030];
bitset<3005> res[300005],g[3005];
int f[3005][3005][2];
void ck(int x,int y){
	vector<int> pr;
	for(int i=1;i<=s;i++){
		bool tx=0,ty=0;
		for(int j:e[i]){
			if(j==x+s) tx=1;
			if(j==y+s) ty=1;
		}
		if(tx&&ty) pr.push_back(i);
		if((int)pr.size()>=2) break;
	}
	cout<<pr[0]<<" "<<x+s<<" "<<pr[1]<<" "<<y+s<<"\n";
	exit(0);
}
void sol(){
	for(int i=1;i<=s;i++){
		col[i]=rand()%2;
	}
	for(int cg=0;cg<=1;cg++){
		for(int i=1;i<=s;i++){
			if(col[i]==cg){
				for(int j:e[i]){
					res[i][j-s]=1;
				}
			}
		}
		for(int i=1;i<=s;i++){
			if(col[i]==cg){
				for(int j:e[i]){
					int w=j-s;
					g[w]|=res[i];
				}
			}
		}
		for(int i=1;i<=t;i++){
			for(int j=i+1;j<=t;j++){
				if(g[i][j]) f[i][j][cg]=1;
			}
		}
		for(int i=0;i<300005;i++){
			res[i].reset();
		}
		for(int i=0;i<3005;i++){
			g[i].reset();
		}
	}
	for(int i=1;i<=t;i++){
		for(int j=i+1;j<=t;j++){
			if(f[i][j][0]&&f[i][j][1]){
				ck(i,j);
			}
		}
	}
	memset(f,0,sizeof(f));
}
signed main(){
	ios::sync_with_stdio(0);
	srand(time(0));
	cin>>s>>t>>m;
	for(int i=1;i<=m;i++){
		int x,y;
		cin>>x>>y;
		e[x].push_back(y);
		e[y].push_back(x);
	}
	for(int l=0;l<=15;l++){
		sol();
	}
	cout<<"-1\n";
}
```

---

### 题解 8：Find 4-cycle

- 作者：_shine_（UID 525141）
- 发布时间：2023-05-11 16:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gg54lm2j

### 题目大意
在一个二分图中，请你找到一个任意长度为 $4$ 的四元环。
### 思路分析
显然在一个四元环中，每个都一定存在节点在左右两边，在找环的时候去找个数为四的环即可。

但显然，在此题中，使用 $n^3$ 的做法会超时，显然考虑把代码优化为 $n^2$ 或 $n$ 的级别，排除 $n$ 级别做法（这样显然不可能），若优化为 $n^2$，显然对式子进行等价变形，考虑使用 $a_{i,j}$，表示在点 $i,j$ 中能通过边到达的共同顶点，在边记录的同时查看是否有这个点，若有，则说明找到了四元环，在此时输出答案即可。
### Code
#### [AC 记录](https://www.luogu.com.cn/record/109929418)
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=3e3+10;
const int maxm=3e5+10;
int n,m,k;
int a[maxn][maxn];
vector<int>e[maxm];

signed main(){
	cin >> n >> m >> k;
	for(int i=1;i<=k;++i){
		int x,y;
		cin >> x >> y;
		e[x].push_back(y-n);
	}
	for(int i=1;i<=n;++i){
		for(int j=0;j<e[i].size();++j){
			for(int k=0;k<e[i].size();++k){
				if(j==k)continue;
				else{
					int x=e[i][j],y=e[i][k];
					if(a[x][y]!=0){
						cout << a[x][y] << " " << x+n << " " << y+n << " " << i << endl;
						return 0;
					}else{
						a[x][y]=i;
					}
				}
			}
		}
	}
	puts("-1");
	return 0;
}
```

---

### 题解 9：AT_abc260_f

- 作者：highkj（UID 381053）
- 发布时间：2023-05-09 16:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3io7q4e9

# 前言
这道题还是十分简单的，考场上没切出来有点可惜。
# 思路
我们可以发现对于一个二分图我们是不是可以把节点分为左右两边，那么我们在找环的时候只用找总个数为四的环，那么我们是不是就能想到一种办法就是既然我们要找总个数为 $4$ 的环那么不就是一边两个点吗，不就有了一种 $n^3$ 的做法吗但是这样会超时，那么我们就去给代码做等价变形，我们发现其实求出两个点能同时到达的点很好求只需要枚举能到达的点然后在看它能走到的另一边的点即可，那么我们是不是可以用一个数组 $g_{i,j}$ 来代表右边的点 $i$ 和 $j$ 能通过一条边共同能到达的点，那么我们在赋值时若 $g_{i,j}$ 已经有值了不就已经构成了一个四个节点组成的环了吗？

听到这里是不是就有一个疑问，就是 $2\leq v_i\leq3\times10^5$ 不是存不下吗？问得好，我们对于两边的点不是拆开来的吗？那么不就不会打搅了吗，所以我们在存边时将前面那些点减掉不就行了吗？对呀，这就是一个离散化呀！

# 代码
```cpp
#include <bits/stdc++.h>
using namespace std ;
#define rep(ix,x,y) for(int ix=x;ix<=y;ix++)
#define rep1(i,x,y) for(int i=x;i>=y;i--)
#define int long long
#define fire signed
int n,m,k;
vector<int>v[300100];
int x,y;
int g[3010][3010];
fire main() {
	cin>>n>>m>>k;
	rep(i,1,k) {
		cin>>x>>y;
		v[x].push_back(y-n); //存边时离散化 
	}
	rep(x,1,n) {
		int l=v[x].size();
		rep(A,0,l-1) {
			rep(B,A+1,l-1) {//避免重复 
				int a=v[x][A],b=v[x][B];
				if(g[a][b]==0) g[a][b]=x; //若还没有能通过一条边到达的点则记录上 
				else {
					cout<<x<<" "<<a+n<<" "<<g[a][b]<<" "<<b+n<<endl; //有了直接输出，记得要加回来 
					return false;
				}
			}
		}
	}
	cout<<"-1\n";
	return false;
}
```

---

### 题解 10：Solution of ABC 260 F

- 作者：Powerless233（UID 347086）
- 发布时间：2022-10-25 07:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d10sftko

给出一种不同于题解的做法。

## Analysis

显然，可能存在的 $4$ 元环，其中一定有 $2$ 个点在 $V_{1}$ 中，另 $2$ 个点在 $V_{2}$ 中。

那么先来考虑朴素的暴力：先在 $V_{2}$ 中枚举点 $i$ ，再枚举点 $i$ 能连向的点 $j,k$ （在 $V_{1}$ 中），再枚举 $V_{2}$ 中的点 $s$ ，判断 $j,k$ 是否都与点 $s$ 连通。

注意，在第一次枚举 $i,j$ 的时候，由于边的数量有上界，所以复杂度是 $O(m)$ 而非 $O(st)$ ，因此，这个暴力的总复杂度是 $O(mst)$ 。

### Optimize 1
我们考虑优化这个暴力。在判断 $j,k$ 与点 $s$ 连通的时候，我们只需要做 二者共同 是 的判断，考虑使用 bitset 优化。在输入时预处理出 $V_{1}$ 中点与 $V_2$ 中的连通情况，在判断时，只需要将 $j,k$ 的 bitset 作 `&` 即可。

```cpp
bitset<M> b[N];

main(){
	for (int i = 1; i <= m; i++)
	{
		x = read(), y = read();
		e[x].push_back(y);
		e[y].push_back(x);
		b[x][y - s] = 1;//注意，这里要减去 s，否则空间将为 O(s^2)
	}
}
```
时间复杂度 $O(\frac{mst}{w})$，其中 $w = 32$，空间复杂度 $O(st)$。

（关于 bitset 的复杂度说法很多，这里不再赘述）

空间上，$3\times 10^5 \times 3 \times 10^3$ 看上去完全开不下，但 bitset 占用的空间是以 bit 作为单位的，因此，它占用的空间为 $\frac{9 \times 10^8}{8 \times 1024 \times 1024}=107$ MB，而这道题足足给了 1 个 G 的内存。

### Optimize 2
我们继续考虑优化。实际上，$j,k$ 没有必要分开枚举，我们考虑开一个临时 bitset $P$ 表示对于当前已经遍历过的 $j$ ，可以连通的点的集合。

![](https://cdn.luogu.com.cn/upload/image_hosting/suwf2e78.png)

在图中，随着 $j$ 的遍历，$P$ 依次为：

```
{1,2,3} -> {1,2,3}
{1,4} -> {1,2,3,4} （有重复，但是重复的是i）
{1,4} -> {1,2,3,4} （找到答案）
```
当前点集与 $P$ 有 $2$ 个相同的点（因为一定会有 $i$ 相同，再找到一个必须有 $2$ 个），就说明找到了答案。

因此，我们只需要依次遍历 $i$ 连通的点 $j$ ，将 $j$ 连通的集合与 $P$ 比较，若有 $2$ 个及以上的相同点，则说明找到答案，否则将 $j$ 连通的集合加入 $P$。

在找答案的时候，我们已经确定了在 $4$ 个点中，有 $i,j$，通过遍历 $P$ ，可以再找出那个 $V_1$ 中的点，剩下的那个点暴力判断连通即可。

时间复杂度 $O(\frac{mt}{w})$，其中 $w = 32$，空间复杂度 $O(st)$。
## Code
```cpp
#include <bits/stdc++.h>
#define LL long long
using namespace std;
inline LL read()
{
	LL res = 0, fl = 1;
	char ch = getchar();
	while (!(ch >= '0' && ch <= '9'))
	{
		if (ch == '-')
			fl = -1;
		ch = getchar();
	}
	while (ch >= '0' && ch <= '9')
		res = (res << 3) + (res << 1) + ch - '0', ch = getchar();
	return res * fl;
}
inline LL max(LL a, LL b) { return a > b ? a : b; }
inline LL min(LL a, LL b) { return a < b ? a : b; }
const LL N = 3e5 + 5, M = 3e3 + 5, inf = 0x3f3f3f3f;
int s, t, m;
vector<int> e[N + M];
bitset<M> b[N], p, tp;
inline void Output(int x, int y, int k)
{
	for (int i = 1; i <= s; i++)
	{
		if (i == y)
			continue;
		int cnt = 0;
		for (int j = 0; j < e[i].size(); j++)
		{
			int to = e[i][j];
			if (to == x || to == k)
				cnt++;
		}
		if (cnt == 2)
		{
			cout << i << ' ' << x << ' ' << y << ' ' << k << '\n';
			return;
		}
	}
}
int main()
{
#ifndef ONLINE_JUDGE
	freopen("test.in", "r", stdin);
	freopen("test.out", "w", stdout);
#endif
	int x, y;
	s = read(), t = read(), m = read();
	for (int i = 1; i <= m; i++)
	{
		x = read(), y = read();
		e[x].push_back(y);
		e[y].push_back(x);
		b[x][y - s] = 1;
	}
	for (int i = s + 1; i <= s + t; i++)
	{
		p.reset();
		for (int j = 0; j < e[i].size(); j++)
		{
			int y = e[i][j];
			tp = p & b[y];
			if (tp.count() > 1)
			{
				int k;
				for (k = s + 1; k <= s + t; k++)
				{
					if (i != k && tp[k - s])
						break;
				}
				Output(i, y, k);
				return 0;
			}
			p |= b[y];
		}
	}
	cout << "-1\n";
	return 0;
}
```

---

### 题解 11：ABC260F题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-10-21 20:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t6a8mvtm

感谢 @[霖ux](https://www.luogu.com.cn/user/520914) 的帮助。

题意：找出给定二分图里任意一个四元环。

因为给定的图是二分图，所以四元环必定两个端点在 $ S $ 上，两个端点在 $ T $ 上，观察到 $ T $ 的大小很小，于是可以枚举所有 $ T $ 中的点对 $ (u,v) $，每次将 $ u,v $ 的所有出边染色，当染色时发现待染色的点已经被染色过的时候，不妨设待染色的颜色为 $ w $，已经染的颜色为 $ x $，则 $ (u,v,w,x) $ 即为答案，如果遍历全部点对没找到答案则为无解。

时间复杂度 $ \mathcal{O}(n^2) $，其中 $ n\leq3000 $ 为 $ T $ 的大小，可以通过。

注意点的编号最大可以达到 $ 3.3 \times 10^5 $ 的级别，否则会越界。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn=4e5+10;
vector<int>G[maxn];
const int maxm=3e3+10;
int mapp[maxm][maxm];
signed main()
{
int s,t,m;
cin>>s>>t>>m;
for(int i=1;i<=m;i++)
{
int u,v;
cin>>u>>v;
G[u].push_back(v-s);
}
vector<int>p;
for(int k=1;k<=s;k++)
{
p.clear();
for(int j=0;j<G[k].size();j++)
p.push_back(G[k][j]);
for(int i=0;i<p.size();i++)
for(int j=0;j<p.size();j++)
if(i!=j)
{
if(mapp[p[i]][p[j]])
{
cout<<mapp[p[i]][p[j]]<<' '<<p[i]+s<<' '<<p[j]+s<<' '<<k;
return 0;
}
else
mapp[p[i]][p[j]]=k;
}
}
cout<<-1;
}
```

---

