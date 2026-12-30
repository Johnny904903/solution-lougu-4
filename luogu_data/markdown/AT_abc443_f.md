# AT_abc443_f [ABC443F] Non-Increasing Number

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 搜索, 广度优先搜索 BFS, 剪枝, 图论建模
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc443_f

## 题目描述

一个正整数 $X$ 被称为**好整数**，当且仅当它满足以下条件：

- 将 $X$ 用十进制表示时，其个位数、十位数、百位数 $\ldots$ 依次构成一个不增序列。
  - 更正式地说，唯一的非负整数序列 $(d_0, d_1, \ldots)$ 满足 $X = \sum_{i=0}^{\infty} d_i 10^i$，并且 $0 \le d_i < 10$，该序列是一个不增序列。

例如，$112389$、$1$ 和 $777$ 都是好整数，但 $443$ 和 $404$ 不是好整数。

给定一个正整数 $N$。

判断是否存在一个好整数是 $N$ 的倍数，如果存在，求出其中最小的那个数。

## 输入格式

输入从标准输入获得，格式如下：

> $N$

## 输出格式

如果不存在好整数是 $N$ 的倍数，输出 $-1$。

如果存在，输出最小的好整数且它是 $N$ 的倍数。

## 样例

### 样例输入 #1

```text
21
```

### 样例输出 #1

```text
126
```

### 样例输入 #2

```text
10
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
3
```

### 样例输出 #3

```text
3
```

### 样例输入 #4

```text
1089
```

### 样例输出 #4

```text
9999999999999999999999
```

## 提示

## 样例解释 1

$126$ 是 $21$ 的倍数，且 $6 \geq 2 \geq 1 \geq 0 \geq \ldots$，因此它是一个好整数。不存在比 $126$ 更小且是 $21$ 的倍数的好整数，因此输出 $126$。

## 样例解释 4

答案可能大于 $2^{64}$。

## 数据范围

- $1 \le N \le 3 \times 10^6$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc443_f [ABC443F] Non-Increasing Number / [SNOW] - 19

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-02-01 12:14
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/6nxk02ks

刚过（

---

考虑大力搜索。具体的，我们不断的从已有状态进行转移，选择一个合法的数字接在原数字末尾。

注意到对于模 $n$ 同余且尾数相同的两个数一定只需要考虑较小的那一个。

于是 `vis` 数组的定义就出来了。

使用 bfs 保证第一个抵达的是最小的结果，时间复杂度也容易发现是 $O(Vn)$，其中数字种类 $V=10$。

做完了……吗？

你准备如何实现呢。

队列里面存放输出的结果和余数吗？恭喜你，字符串拼接的大常数炸飞你。

正确做法是存末尾数字和余数，然后另外开个链表，最后沿着链表把答案拎出来。

MLE 了？请不要使用 `#define int long long`。

做完了。

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x&(-x)
#define mod 998244353
using namespace std;
int vis[3000005][15];
int pre[3000005][15];
int out[3000005][15];
void solve(){
    int n;
    cin>>n;
    queue<pair<int,int>>q;
    if(n%10==0){
        cout<<-1;
        return;
    }
    if(n<10){
        cout<<n;
        return;
    }
    for(int i=1;i<10;i++){
        q.push({i,i});
        vis[i][i]=1;
        pre[i][i]=-1;
        out[i][i]=-1;
    }
    while(!q.empty()){
        int s=q.front().first;
        int x=q.front().second;
        q.pop();
        if(x==0){
            string ret;
            char c=s+'0';ret+=c;
            for(int i=pre[x][s],j=out[x][s];i!=-1;){
                c=j+'0';
                ret+=c;
                int xi=i;
                int xj=j;
                i=pre[xi][xj];
                j=out[xi][xj];
            }
            reverse(ret.begin(),ret.end());
            cout<<ret;
            return;
        }
        for(int i=s;i<10;i++){
            int nx=x;
            nx=nx*10+i;
            nx%=n;
            if(!vis[nx][i]){
                out[nx][i]=s;
                pre[nx][i]=x;
                q.push({i,nx}),vis[nx][i]=1;
            }
        }
    }
    puts("-1");
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 她的目的地是大街旁的路边摊。
// 那里好像是间诚实商店，只有放著投钱的钱箱。

// 她在那里做了坏事。
// 所以我也立刻出面制止。

//「不可以喔，要好好付钱才对。」

// 边说，我边把手放上她的肩膀。
```

交了 9 发。

---

### 题解 2：题解：AT_abc443_f [ABC443C] Non-Increasing Number

- 作者：Taikoier_Ura（UID 1401095）
- 发布时间：2026-01-31 23:18
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/97bpdoyi

## 说在前面

不是 ** atcoder 出题人把暴力题放在 T6 何意味？

前置芝士：BFS。

## 题目分析

我们求一个数能被 $n$ 整除，就可以把它转变成类似于这样的形式：
$$
\sum _ {i = 1} ^ {\infty} d _ i \times 10 ^ i \bmod n = 0
$$
于是有了一个思路，我们能不能逐位在最后面添加数字，那么当前的余数 $r$ 就是前面数字的余数乘十加上当前数字再对 $n$ 取模，即 $r' \times 10 + x \bmod n$。

可以搜索吗？可以的。

我们按照位数从小到大搜索，每次取出队首，然后在其末尾添加数字，计算余数，再扔到队列里。根据 BFS 的**两段性和单调性**，一定存在一个分界点，使得其前面的长度都为 $len$，其后面的长度都为 $len + 1$，并且数字一定单调递增。因此算法是正确的。

那么这道题的难点就在，如何判断哪些数字是无用的？

首先，当前的数只和上一个数字的余数 $r$ 以及当前添加的数字 $x$ 有关。如果 $r$ 和 $x$ 都在之前出现过，说明这个数字是**无用**的。所以标记 $vis _ {i,j}$ 表示余数为 $i$、数字为 $j$ 是否出现过。这个东西的空间复杂度是 $O(10 \times n)$ 的，因此算法最多进行 $10 \times n$ 次，时间复杂度 $O(n)$。

我们再统计一个 $pre$ 数组，表示当前数字从 $x$ 转移过来时，$x$ 的余数和最后一位数字。搜索到合适条件后直接从当前余数和数字不停地跳 $pre$，再翻转一下，就能得到答案了。

补充一点，一个数字的最后一位和余数能**唯一确定**本题中队列内的**任意一个数字**。可以在时间复杂度部分找到证明。

## 完整代码

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

namespace zcq_qwq {
    const int N = 3e6 + 5;

    int n;

    bool vis[N][10];

    pair<int, int> pre[N][10];

    void main() {
        cin >> n;
        queue<pair<int, int> > q;
        for (int i = 1; i <= 9; i++) {
            int r = i % n;
            if (r == 0) {
                cout << i << endl;
                return;
            }
            if (!vis[r][i]) {
                vis[r][i] = true;
                pre[r][i] = {-1, i};
                q.push({r, i});
            }
        }
        while (!q.empty()) {
            int u = q.front().first;
            int lst = q.front().second;
            q.pop();
            for (int i = lst; i <= 9; i++) {
                int r = (u * 10 + i) % n;
                if (!vis[r][i]) {
                    vis[r][i] = true;
                    pre[r][i] = {u, lst};
                    if (r == 0) {
                        vector<int> num;
                        int v = r, la = i;
                        while (~v) {
                            num.push_back(la);
                            int tv = pre[v][la].first;
                            int tla = pre[v][la].second;
                            v = tv, la = tla;
                        }
                        reverse(num.begin(), num.end());
                        for (auto i : num) cout << i;
                        return;
                    }
                    q.push({r, i});
                }
            }
        }
        cout << -1 << endl;
    }
}

signed main() {
    zcq_qwq::main();
    return 0;
}

/* 
*/
```

## 说在后面

若代码、思路讲解有误，欢迎提出！

---

### 题解 3：题解：【ABC443】F - Non-Increasing Number

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-01-31 21:19
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oyfa1gaz

# 题解：【ABC443】F - Non-Increasing Number

题面：[【ABC443】F - Non-Increasing Number](https://atcoder.jp/contests/abc443/tasks/abc443_f)。

## 题目简述

正整数 $X$ 被称为**好整数**，当且仅当它满足：当 $X$ 用十进制表示时，其个位、十位、百位……构成一个**非递增**序列。

给定一个正整数 $N$，判断是否存在一个**好整数**是 $N$ 的倍数，如果存在，找出满足条件的最小好整数。

### 数据范围

- $1 \leq N \leq 3 \times 10^6$；

- 所有输入值均为整数。

## 主要思路

AtCoder 很少见的有高精度数字的题。

最暴力的思路是：枚举 $N$ 的倍数。但这样做肯定超时。

分析一下，会发现暴力思路没有考虑“好整数”，那么如果从“好整数”出发去构造，问题就变成了“状压 + BFS”。

主要有两步：**BFS 队列初始化** 和 **BFS 处理**。

### 状态编码

设原数字 $O$ 的状态编码为 $C$，那么：

- $C = (O \bmod N) \times 9 + (O \bmod 10 - 1)$；

- $O \bmod N = C \div 9$；

- $O \bmod 10 = (C \bmod 9) + 1$。

这样既可以存储有效信息（“当前余数”和“末尾用于构造‘好整数’的数字”），也可以节省空间（状态数组的大小为 $N \times 9$），并且不会出现冲突。

状态数组 $F$ 的初始值均为 $-1$（因为是无符号整型，所以会保留为 $4294967295$）。

### BFS 队列初始化

即初始最低位数 $0 \sim 9$。

注意，如果最低位数已经是 $N$ 的倍数，直接输出并结束程序。

如果状态未被处理，就把这个数放进 BFS 队列。

### BFS 处理

整个过程中，保证 BFS 里处理的序列为“好整数”。

每次处理时，处理新的状态 $h = r \times 9 + (i - 1)$，并且在 $F$ 中标记。

为了节省空间，`unsigned` 的 $32$ 位中，分配前 $28$ 位用来存储前驱，后 $4$ 位用来存储当前位。

当处理时余数为 $0$，就意味着已经找到了满足条件的最小整数（因为 BFS 是从小到大处理的），此时，根据状态处理最终答案（字符串）：设 $s$ 为 $h$，不断计算前驱，最终构造出答案。

## 代码解析

### BFS 队列初始化

```cpp line-numbers
for (int i = 1; i <= 9; i++) {
    int res = i % n * 9 + (i - 1); // 计算每个的状态
    if (i % n == 0) {
        cout << i << endl;
        return 0;
    }
    if (f[res] == -1u) {
        f[res] = i; // 因为没有前驱（即前驱为 0 << 4，没有必要），所以直接设为 i
        q.push(res);
    }
}
```

### BFS 处理

```cpp line-numbers
while (!q.empty()) {
    int t = q.front(); q.pop();
    for (int i = (t % 9 + 1); i <= 9; i++) {
        int r = ((t / 9 * 10) % n + i) % n; // 余数
        int h = r * 9 + (i - 1); // 新状态
        if (f[h] != -1u) {
            continue;
        }
        f[h] = (t << 4) | i; // 分配前 28 位用来存储前驱，后 4 位用来存储当前位
        if (!r) {
            string ans;
            int s = h;
            while (true) {
                ans += '0' + (f[s] & 15); // 这一位的数字（转为字符）
                int fa = (f[s] >> 4); // 计算前驱
                if (!fa) { // 有且仅有个位的前驱为 0，因此此时已经处理完了这个数
                    break;
                }
                s = fa; // 置为前驱
            }
            reverse(ans.begin(), ans.end()); // 注意原来是从个位开始的
            cout << ans << endl;
            return 0;
        }
        q.push(h);
    }
}
```

## 时间复杂度

可以看出，BFS 每次扩展 $9$ 个状态，总共访问 $81 \times N$ 个状态，因此时间复杂度为 $O(N)$。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2026-01-31
// Writer: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <queue>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n;
    cin >> n;
    vector<unsigned> f(n * 9, -1u);
    queue<int> q;
    for (int i = 1; i <= 9; i++) {
        int res = i % n * 9 + (i - 1);
        if (i % n == 0) {
            cout << i << endl;
            return 0;
        }
        if (f[res] == -1u) {
            f[res] = i;
            q.push(res);
        }
    }
    while (!q.empty()) {
        int t = q.front(); q.pop();
        for (int i = (t % 9 + 1); i <= 9; i++) {
            int r = ((t / 9 * 10) % n + i) % n;
            int h = r * 9 + (i - 1);
            if (f[h] != -1u) {
                continue;
            }
            f[h] = (t << 4) | i;
            if (!r) {
                string ans;
                int s = h;
                while (true) {
                    ans += '0' + (f[s] & 15);
                    int fa = (f[s] >> 4);
                    if (!fa) {
                        break;
                    }
                    s = fa;
                }
                reverse(ans.begin(), ans.end());
                cout << ans << endl;
                return 0;
            }
            q.push(h);
        }
    }
    cout << -1 << endl;
    return 0;
}
```
:::

## 参考资料

本题解在以下**一个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc443_f#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

### 题解 4：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：xieqx0709（UID 1036190）
- 发布时间：2026-02-01 09:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/af07v09k

~~上分场变成上坟场了。~~

赛时 ```wa*25``` 不知道咋回事，赛后重构代码就过了。
### 题意
给你一个整数 $n$，求最小的 $x$，$x$ 为 $n$ 的倍数，且从最高位到最低位单调不减。没解输出 ```-1```。
### 思路
好像是简单搜索……

首先，用 $f_{i,j}$ 表示是否有一个模 $n$ 为 $i$ 的，最后一位为 $j$ 的数被搜到。

设现在搜到了一个数，它最高位到最低位单调不减，模 $n$ 为 $x$，最后一位是 $y$ ,用字符串表示为 $z$。

如果 $x=0$，即这个数模 $n$ 等于 $0$，那么 $z$ 就是答案。

否则给这个数添一位。因为这个数现在的最后一位为 $y$，所以枚举 $y$ 到 $9$，组成一个新的数，判重后放进队列里，然后继续向下搜就行了。

具体实现见代码，感觉 ```E,F<<<<<<D``` 但是赛时挂了 qwq。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define ull unsigned long long
#define endl "\n"
#define pb push_back
#define gc getchar
#define is isdigit
#define dou(___) cout<<fixed<<setprecision(___)
#define use_rng mt19937 rng(time(0))
using namespace std;
inline int rd(){int f=1,p=0;char c=gc();while(!is(c)&&c!=45)c=gc();
if(c==45)f=-1,c=gc();while(is(c))p=(p<<3)+(p<<1)+(c^48),c=gc();return f*p;}
const int inf=LLONG_MAX-1;

int n;
bool f[3000005][10];
queue<tuple<int,int,string>> q;

signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    n=rd();
    for(int i=1;i<=9;i++)
        if(!f[i%n][i])f[i%n][i]=1,q.push({i%n,i,to_string(i)});//第一位当然可以随便取，当然0不行
    while(!q.empty())
    {
        auto [x,y,z]=q.front();q.pop();
        if(x==0)cout<<z,exit(0);//达到要求直接输出答案
        for(int i=y;i<=9;i++)
        {
            int ne=(x*10+i)%n;
            if(!f[ne][i])f[ne][i]=1,q.push({ne,i,z+to_string(i)});//没有重复的就扔进去继续搜
        }
    }
    cout<<-1;//无解输出-1
    return 0;
}
```

---

### 题解 5：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2026-02-01 13:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w74kb3l0

本题需要求出 $n$ 的倍数中从高位到低位数字单调不减的最小数，由于要求出最小，不难想到使用 bfs 解决。但如果是朴素的 bfs，样例 4 就已经炸飞了，考虑优化。

为了避免重复搜索，我们需要记录某种状态是否被访问过，显然，如果之前访问过除以 $n$ 的余数、最后一位数字都与当前数相等的数，就不需要再搜索当前数了。

因此可以使用数组 $vis_{r,d}$ 表示除以 $n$ 余数为 $r$ 且最后一位为 $d$ 的数是否搜索到过。

由于每种状态最多访问一次，最终时间复杂度为大常数 $O(n)$。

代码：
```cpp
struct node{
	int mod;
	int last;
	string str;
};
void solve(){
	int n;
	cin>>n;
	if(n%10==0){
		cout<<-1<<endl;
		return;
	}
	vector<vector<bool>>vis(10,vector(n,false));
	queue<node>q;
	for(int d=1;d<=9;++d){
		int mod=d%n;
		if(mod==0){
			cout<<d<<endl;
			return;
		}
		if(!vis[d][mod]){
			vis[d][mod]=true;
			q.push({mod,d,to_string(d)});
		}
	}
	while(!q.empty()){
		node tp=q.front();
		q.pop();
		for(int d=tp.last;d<=9;++d){
			int nmod=(tp.mod*10+d)%n;
			string nstr=tp.str+to_string(d);
			if(nmod==0){
				cout<<nstr<<endl;
				return;
			}
			if(!vis[d][nmod]){
				vis[d][nmod]=true;
				q.push({(int)nmod,d,nstr});
			}
		}
	}
	cout<<-1<<endl;
}
```

---

### 题解 6：AT_abc443_f [ABC443F] Non-Increasing Number 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-02-01 14:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/31lcog7d

> 我们称一个数为“好整数”当且仅当它从最高位开始的数位上的数字构成一个单调不降的序列。
>
> 求是否存在 $n$ 的倍数使得它是一个“好整数“，若存在输出最小值。
>
> $1\le n\le 3\times 10^6$。

一开始因为状态少记了当前位填的数 $k(k\in [0,9])$ 于是 WA 了吃了一发罚时。

$n$ 的倍数这个条件看着就很同余最短路，

然后这个甚至不用跑最短路，我们直接 bfs，把数的位数作为阶段，然后这个数位填的数小的状态放在前面，优先拓展，于是第一次到达模 $n$ 余数为 $0$ 的状态时得到的一定是满足条件的数的最小值。

然后记录 $vis_{rem,k}/dis_{rem,k}/pre_{rem,k}$ 表示当前余数为 $rem$ 且最后一位填的是 $k$ 的状态是否到达过/需要的最少位数/前驱状态（$pre$ 记录的是一个 pair）。

然后当到达 $rem=0$ 的状态时用 $pre$ 把之前的数位填的数都跑出来再输出即可。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define ull unsigned long long
#define ld long double
#define PII pair<int,int>
using namespace std;
const int MAXN = 3e6 + 10;

int mod;
PII pre[MAXN][10];
int ans[MAXN];
bool vis[MAXN][10];

int main(){
	scanf("%d",&mod);
	queue<PII>q;
	FL(i,1,9){
		int rm=i%mod;
		if(!vis[rm][i]){
			vis[rm][i]=1,pre[rm][i]={-1,-1};
			q.push({rm,i});
		}
	}
	if(mod<=9) printf("%d\n",mod),exit(0);
	while(!q.empty()){
		int rem=q.front().first,las=q.front().second;
		q.pop();
		FL(k,las,9){
			int rm=(rem*10+k)%mod;
			if(!vis[rm][k]){
				vis[rm][k]=1,pre[rm][k]={rem,las};
				q.push({rm,k});
				if(!rm){
					int cnt=0;
					while(rm!=-1){
						ans[++cnt]=k;
						PII p=pre[rm][k];
						rm=p.first,k=p.second;
					}
					FR(i,cnt,1) printf("%d",ans[i]);
					exit(0);
				}
			}
		}
	}
	puts("-1"); 
}
```

---

### 题解 7：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：deepthinker（UID 1017740）
- 发布时间：2026-02-01 12:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lo5jms35

## 思路
我们要求最小的「好整数」且是 $N$ 的倍数。「好整数」定义为**从低位到高位数字非递增**。如果当前数字末尾是 $d$，那么下一位数字必须 $\le d$，才能保持非递增性质。最后对余数进行数位 dp 即可。

核心代码：
```cpp

void cal(int r, int d)
{
    cnt = 0;
    while (r != -1)
    {
        ans[++cnt] = d;
        PII p = pre[r][d];
        r = p.first;
        d = p.second;
    }
    for (int i = cnt; i >= 1; i--)
        cout << ans[i];
    cout << '\n';
}

int main()
{
    ios int n;
    cin >> n;

    if (n % 10 == 0)
    {
        cout << -1;
        I love Sasuke forever
    }

    queue<PII> q;
    for (int i = 1; i <= 9; i++)
    {
        int r = i % n;
        vis[r][i] = 1;
        pre[r][i] = {-1, -1};
        dig[r][i] = i;
        q.push({r, i});
    }

    while (!q.empty())
    {
        auto [r, last] = q.front();
        q.pop();

        if (r == 0)
        {
            cal(r, last);
            I love Sasuke forever
        }

        for (int nd = last; nd <= 9; nd++)
        {
            int nr = (r * 10 + nd) % n;
            if (!vis[nr][nd])
            {
                vis[nr][nd] = 1;
                pre[nr][nd] = {r, last};
                dig[nr][nd] = nd;
                q.push({nr, nd});
            }
        }
    }

    cout << -1;
```

---

### 题解 8：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：Gavinzhou（UID 1320771）
- 发布时间：2026-02-01 12:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hwobqj5

感觉这题放 F 有点水了。

容易想到 BFS，记录下当前的数字和余数。但是这样子时间复杂度会爆。

这时我们可以想到可以维护一个值来表示当前数字最后一位，用一个数组 $vis$ 来存最后一位和余数用来剪枝。

代码没有什么细节，只需要注意数字是用 string 来存。

注意卡卡常，如用存储最后一位而不是在字符串内看，数组的类型等。

```cpp
//  Gavinzhou's code
#include<bits/stdc++.h>
using namespace std;
//#define LOCAL
#define in freopen("xx.in","r",stdin)
#define out freopen("xx.out","w",stdout)
#define int long long
#define endl '\n'
#define FastIO std::ios::sync_with_stdio(false);cin.tie(0);
#define fi first
#define se second
#define dis(x1,y1,x2,y2) (sqrt(abs(x1-x2)*abs(x1-x2)+abs(y1-y2)*abs(y1-y2)))
using PII=pair<int,int>;
/*-------------------------------------------------*/
int n;
struct Node{
  string num;//数字
    int lst,mod;  //最后一位和余数
};
bool vis[10][3000005];
void solve(){
    cin>>n;
    queue<Node>q;
    if(n<10){//特判
        cout<<n;
        return;
    }
    if(n==10){//特判，因为 10 的倍数最后一位是 0，不能满足条件
        cout<<-1;
        return ;
    }
    for(int i=1;i<=9;i++){
        q.push({to_string(i),i,i});
        vis[i][i]=1;
    }
    while(!q.empty()){
        auto [num,lst,mod]=q.front();//结构化绑定
        q.pop();
        if(mod==0){//能整除
            cout<<num;
            return ;
        }
        for(int i=lst;i<=9;i++){
            if(vis[i][(mod*10+i)%n]) continue;//如果以前遇到过模数一样，最后一位也一样的数，就不放入队列
            q.push({num+to_string(i),i,(mod*10+i)%n});
            vis[i][(mod*10+i)%n]=1;
        }
    }
    cout<<-1;
}
/*------------------------------------------------------*/
signed main(){
  FastIO;//注意加快读
#ifdef LOCAL
    in;
    out;
#endif
  int t;
  t=1;
  //  cin>>t;
  while(t--){
    solve();
  }
  return 0;
}
```

[AC 通过。](https://atcoder.jp/contests/abc443/submissions/72923146)

---

### 题解 9：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：szh_AK_all（UID 939431）
- 发布时间：2026-02-01 09:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2v3n26r8

抽象题。

首先可以发现若 $n$ 为 $10$ 的倍数则无解，因为个位永远都是 $0$，否则有解。然后可以发现答案的位数应该不会太大，而合法的数的个数是很少的，所以考虑爆搜。

使用 bfs，记录一下当前的最后一位是谁，以及对 $n$ 取模后的结果，然后再记录它是由谁转移过来的，碰到第一个对 $n$ 取模后结果为 $0$ 的数直接回溯输出即可。

### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
bool vis[11][3000005];
int us[11][3000005], pm[11][3000005], pl[11][3000005];

int main() {
	int n;
	cin >> n;
	if (n % 10 == 0) {
		cout << "-1";
		return 0;
	}
	if (n == 1) {
		cout << "1";
		return 0;
	}
	queue<pair<int, int>>q;
	for (int d = 1; d <= 9; d++) {
		int x = d % n;
		if (x == 0) {
			cout << d;
			return 0;
		}
		if (!vis[d][x]) {
			vis[d][x] = 1;
			us[d][x] = d;
			pm[d][x] = pl[d][x] = -1;
			q.push(make_pair(d, x));
		}
	}
	while (!q.empty()) {
		auto x = q.front();
		q.pop();
		for (int nd = x.first; nd <= 9; nd++) {
			int nm = (x.second * 10 + nd) % n;
			if (!vis[nd][nm]) {
				vis[nd][nm] = 1;
				us[nd][nm] = nd;
				pm[nd][nm] = x.second;
				pl[nd][nm] = x.first;
				if (!nm) {
					string ans;
					int nod = nd, nom = nm;
					while (nod != -1) {
						ans += (char)('0' + us[nod][nom]);
						int x = pl[nod][nom], y = pm[nod][nom];
						nod = x, nom = y;
					}
					reverse(ans.begin(), ans.end());
					cout << ans;
					return 0;
				}
				q.push(make_pair(nd, nm));
			}
		}
	}
	cout << "-1";
}
```

---

### 题解 10：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：___bncdbd___（UID 1841574）
- 发布时间：2026-02-01 13:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8xss6278

同余最短路。

定义 $f_{d,x}$：末尾是 $x$ 且除以 $N$ 余数为 $d$ 的数的最小位数。

显然有转移：$f_{(10d+x'),x'}\gets f_{d,x}+1$（$x\le x' \le 9$）。  
其中，$x\le x' \le 9$ 保证了这个数是一个“好数”。

起始状态：$f_{0,0}=0$。当转移到 $f_{0,x}$ 这样的状态时就找到答案了。

同时，还要记录每个状态是由哪个状态转移来的，找到答案时要回溯输出数字。无解就是不可达。

跑 BFS 即可。

## Code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define rep(i,x,y) for(int i=(x);i<=(y);++i)
#define down(i,x,y) for(int i=(x);i>=(y);--i)
#define fi first
#define se second
#define mkp make_pair
#define eb emplace_back
#define pb push_back
#define il inline
using namespace std;
const int inf=0x3f3f3f3f;
int n;
int f[3000006][12];
pair<int,int> from[3000006][12];
signed main(){
	scanf("%d",&n);
	rep(i,0,n-1){//初始化 
		rep(j,0,10){
			f[i][j]=inf;
			from[i][j]=mkp(-1,-1);
		}
	}
	f[0][0]=0;//起始状态 
	queue<pair<int,int> > q;
	q.push(mkp(0,0));
	while(q.size()){
		int d=q.front().fi,last=q.front().se;
		q.pop();
		rep(i,max(1,last),9){
			int nd=(d*10ll+i)%n;
			if(f[nd][i]!=inf)break;
			f[nd][i]=f[d][last]+1;//转移 
			from[nd][i]=mkp(d,last);
			q.push(mkp(nd,i));
			if(!nd){//找到答案 
				vector<int> tmp;
				int cur1=nd,cur2=i;
				while(cur1!=0||cur2!=0){
					tmp.eb(cur2);
					auto res=from[cur1][cur2];
					cur1=res.fi,cur2=res.se;//往回找 
				}
				while(tmp.size()){
					printf("%d",tmp.back());tmp.pop_back();//倒序输出 
				}
				return 0;
			}
		}
	}
	printf("-1");//无解 
	return 0;
}

```

[AC Submission](https://atcoder.jp/contests/abc443/submissions/72924196)

~~我太菜了，没场切。~~

---

### 题解 11：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：Star_F（UID 1014580）
- 发布时间：2026-02-01 14:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9thykxqx

## 题目思路：
设 $dp_{x,c}$ 表示一个数除以 $X$ 的余数等于 $x$，且最后一位为 $c$ 的最小位数，我们枚举新加的一位进行转移：$dp_{x,c}\to dp_{(x\times 10+c')\bmod X,c'}$。于是我们使用 BFS，然后从小到大枚举 $c'$，第一次出现 $x=0$ 输出答案即可，否则加入队列。时间复杂度 $\mathcal{O}(n)$，$10$ 倍常数。

细节：观察样例发现需要高精度。

---

### 题解 12：题解：AT_abc443_f [ABC443F] Non-Increasing Number

- 作者：FHQ_Treap（UID 1120828）
- 发布时间：2026-02-01 12:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4tt4qp43

考虑设 $f_{i,j}$ 表示此数模 $N$ 的余数为 $i$，而最高位是 $j$ 时的最少位数。那么拓展式很容易写出：
$$
f_{i,j} = f_{(10 \times i+d) \bmod N,d}
$$
很显然可以用 BFS 维护。

那么这道题就做完了？还没有，我们记录答案的时候需要再维护一个数组，记录每一个状态是从哪一个状态来的。

我们维护最好是从最高位开始，这样的话，整个数就不能存在 $0$，这其实也是好整数的性质，原理显然。

这里我是采用将二维数组，改成一维的形式，也就是 $f_{i,j}$ 变成了 $f_{10 \times i+j}$。
::::warning[一个坑点]
我写完信心满满地提交之后，发现跑得[很慢](https://atcoder.jp/contests/abc443/submissions/72923076)，虽然还是过了，但是如果时间限制是 1s 的话，我就过不了了！！于是我抱着猜一猜的心思改了一下，[结果](https://atcoder.jp/contests/abc443/submissions/72923159)……跑这么快？于是我们有了如下定理：`string` 类变量如果直接赋值成一个 `char` 类型的变量加上自身会变得很慢，但是如果是直接用自身加上同一个 `char` 类型的变量会跑得飞快！！！
::::
::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 3e7+5;
int q[N];
int d[N];
int b[N];
int main()
{
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
	int n;
	cin >> n;
	int nn = 10*n;
	for(int i = 1;i<nn;++i)
	{
		d[i] = 1e9;
	}
	int h = 1,t = 1;
	q[1] = 0;
	while(h<=t)
	{
		int num = q[h];
		++h;
		int x = num/10;
		int y = num%10;
		for(int i = max(1,y);i<10;++i)
		{
			int xx = (10*x+i)%n;
			int yy = 10*xx+i;
			if(d[yy]!=1e9)
			{
				break;
			}
			d[yy] = d[num]+1;
			q[++t] = yy;
			b[yy] = num;
			if(xx == 0)
			{
				string ans;
				while(yy)
				{
					ans+=char(yy%10+'0');
					yy = b[yy];
				}
                reverse(ans.begin(),ans.end());
				cout << ans;
				return 0;
			}
		}
	}
	cout << -1;
    return 0;
}
```
::::

---

