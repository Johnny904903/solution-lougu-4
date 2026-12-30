# AT_abc146_f [ABC146F] Sugoroku

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc146_f

## 题目描述

ABC146F 双六


高桥君在玩双六棋，棋盘格由用$0$到$N$编号的共$N+1$个格子构成。每一回合，高桥君会扔一个点数$1$到$M$的骰子。如果高桥君当前在第$i$格，骰子扔出$k$点，高桥君就前进到第$i+k$格。 如果此时$i+k > N$，高桥君立刻输掉。另外，棋盘上还有若干个“GameOver格”，如果高桥停在这些格子，也立刻输掉游戏。

假设高桥君可以自由控制骰子的点数，那么他从$0$号格子出发，到达$N$号格子，最短需要多少回合？输出用最短回合到达$N$格时，每回合骰子的点数组成的序列；如果无法到达$N$号格子，输出-1。

## 输入格式

第1行，两个正整数$N,M$

第2行，一个长为$N+1$的字符串$S$。$S_i=0$表示第$i$格是一个普通格子；$S_i=1$表示第$i$格是一个GameOver格。

## 输出格式

输出用最短回合到达$N$格时，每回合骰子的点数组成的序列，若有多种序列回合数都是最短，输出其中字典序最小的。

如果无法到达$N$号格子，输出-1。

【输入样例\#1】

```
9 3
0001000100
```

【输出样例\#1】

```
1 3 2 3
```

## 样例

### 样例输入 #1

```text
9 3
0001000100
```

### 样例输出 #1

```text
1 3 2 3
```

### 样例输入 #2

```text
5 4
011110
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
6 6
0101010
```

### 样例输出 #3

```text
6
```

## 提示

按$1,3,2,3$的顺序扔出骰子的点数，高桥君会经过第$1,4,6$格最终到达第$9$格。

无法在$3$次以内到达第$9$格。$1,3,2,3$是所有$4$次到达第$9$格的点数序列中，字典序最小的。


$1 \le N \le 10^5$

$1 \le M \le 10^5$

$S$长度为$N+1$，只由字符'0'和'1'组成，保证$S_0=0$，$S_N=0$。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：AT_abc146_f

- 作者：zjc5（UID 671258）
- 发布时间：2023-03-20 13:56
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/xln3mehc

[题目链接](https://www.luogu.com.cn/problem/AT_abc146_f)

**思路：**

如果这题只是要求最少的步数，应该怎么做？

很明显，可以用贪心。对于第 $i$ 个点，只要到达 $s_{i+1}...s_{i+m}$ 中最后一个 $0$ 的位置。

但是这种方法求出的字典序肯定是最大的，但题目要求的是字典序最小。那么就可以**倒序**枚举，使第 $i$ 个位置变成第 $n-i$ 个位置，字典序就是最小的了。

代码时间复杂度 $O(n)$。

```cpp
#include<stdio.h>
int n,m,t,p,i,ans[100010],tot;
char s[100010];
int main(){
	scanf("%d%d%s",&n,&m,s+1);
	n++;//这里把下标看成1~n+1
	t=p=n;
	for(i=n;i>m;){
		for(;p>=i-m;p--)
			if(s[p]=='0') t=p;
		if(t>=i){//无法再跳
			puts("-1");
			return 0;
		}
		ans[++tot]=i-t;
		i=t;
	}
	if(i>1) printf("%d ",i-1);//未到达，再跳一步
	for(int j=tot;j;j--)
		printf("%d ",ans[j]);
	return 0;
}
```

---

### 题解 2：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：xzxakIOI（UID 1569747）
- 发布时间：2025-08-27 15:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vgkn6q63

其实也可以不用单调队列就做出来了。

## 思路

本题中要维护两个最小值：回合最小和字典序最小。
- 先看回合最小，我们只需要在每次前进时走到能往前走的最远下标，就可以求出回合最小。
- 但这样的话所得到的字典序就会最大，因为只要能从起点走到终点，就可以从终点原路返回到起点，而且回合数一样，于是想到从后往前遍历，也是每次前进时走到能往前走的最远下标，这样既维护了回合最小值，又保证了字典序最小。

### 1. 预处理

先从后往前预处理出每个点及它以后第一个不为“GameOver 格”的下标，以便查询，复杂度为 $O(n)$。

### 2. 遍历

判断如果能走到的所有地方都为“GameOver 格”，则说明 $1$ 到 $n$ 之间走不通，否则把 $i$ 更新为往前走所能走到的最远下标。

### 3. 输出

由于是倒序遍历，所以可以用栈暂时存上答案的下标，结束后在输出下标的差就好了。

本蒟蒻的第一篇题解，大佬勿喷。

## Code:
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1e5 + 20;
int n, m, cnt, ans, num[N];
string s;
stack<int> stk;

signed main(){
    cin >> n >> m >> s;
    num[n] = n;
    for(int i = n - 1; i >= 0; i--){
        if(s[i] == '1') num[i] = num[i + 1];
        else num[i] = i;
    }
    for(int i = n; i > 0; ){
        if(i == num[max(0ll, i - m)]){
            cout << -1;
            return 0;
        }
        stk.push(i);
        i = num[max(0ll, i - m)];
    }
    while(!stk.empty()){
        cout << stk.top() - ans << ' ';
        ans = stk.top();
        stk.pop();
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-08-27 11:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bid0cpw9

一眼 DP。不加优化的 $O(NM)$ 时间复杂度的 DP 很好写。定义 $f_i$ 为到达第 $i$ 格的最小次数。从前 $m$ 个位置中为 $0$ 的位置转移，同时记录从哪里转移。最后从 $N$ 倒推到 $1$ 就知道是怎么走的了。
```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=1e5+1;
int n,m;
char c[N];
int f[N],ans[N];
stack<int> s;
int main(){
	scanf("%d%d%s",&n,&m,c);
	for(int i=1;i<=n;i++){
		f[i]=1e9;
		ans[i]=1e9; 
	}
	for(int i=1;i<=n;i++){
		if(c[i]==49) continue;
		for(int j=max(0,i-m);j<i;j++){
			if(c[j]==49) continue;
			if(f[j]+1<f[i]){
				f[i]=f[j]+1;
				ans[i]=j;
			}
		}
	}
	if(f[n]==1e9){
		puts("-1");
		return 0;
	}
	int p=n;
	while(p){
		s.push(p-ans[p]);
		p=ans[p]; 
	}
	while(!s.empty()){
		printf("%d ",s.top());
		s.pop();
	}
	putchar('\n');
	return 0;
}
```
$O(N)$ 的 DP 加一个单调队列优化就行了。单调队列维护 $f$，单调递增，维护可以用来转移的点。这样转移就可以 $O(1)$ 完成。
```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=1e5+1;
int n,m;
char c[N];
int f[N],ans[N];
vector<int> s;
int t[N],l=1,r;
int main(){
	scanf("%d%d%s",&n,&m,c);
	for(int i=1;i<=n;i++){
		f[i]=1e9;
		ans[i]=1e9; 
	}
	t[++r]=0;
	for(int i=1;i<=n;i++){
		while(l<=r&&i-t[l]>m) ++l;
		if(c[i]==49) continue;
		if(l<=r){
			f[i]=f[t[l]]+1;
			ans[i]=t[l];
			while(l<=r&&f[i]<f[t[r]]) --r;
			t[++r]=i;
		}
	}
	if(f[n]==1e9){
		puts("-1");
		return 0;
	}
	int p=n;
	while(p){
		s.push_back(p-ans[p]);
		p=ans[p]; 
	}
	for(int i=s.size()-1;i>=0;i--){
		printf("%d ",s[i]);
	}
	putchar('\n');
	return 0;
}
```
[AC 记录](https://atcoder.jp/contests/abc146/submissions/68836336)。

---

### 题解 4：AtCoder ABC146F

- 作者：ace_amuro（UID 182679）
- 发布时间：2021-04-14 11:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9b7em2km

# 题目翻译

ABC146F 双六

【题目描述】

高桥君在玩双六棋，棋盘格由用 $0$ 到 $N$ 编号的共 $N+1$ 个格子构成。每一回合，高桥君会扔一个点数 $1$ 到 $M$ 的骰子。如果高桥君当前在第 $i$ 格，骰子扔出 $k$ 点，高桥君就前进到第 $i+k$ 格。 如果此时 $i+k > N$ ，高桥君立刻输掉。另外，棋盘上还有若干个“GameOver格”，如果高桥停在这些格子，也立刻输掉游戏。

假设高桥君可以自由控制骰子的点数，那么他从 $0$ 号格子出发，到达 $N$ 号格子，最短需要多少回合？输出用最短回合到达 $N$ 格时，每回合骰子的点数组成的序列；如果无法到达 $N$ 号格子，输出-1。

【输入格式】

第1行，两个正整数 $N,M$ 

第2行，一个长为 $N+1$ 的字符串 $S$ 。 $S_i=0$ 表示第 $i$ 格是一个普通格子； $S_i=1$ 表示第 $i$ 格是一个GameOver格。

【输出格式】

输出用最短回合到达 $N$ 格时，每回合骰子的点数组成的序列，若有多种序列回合数都是最短，输出其中字典序最小的。

如果无法到达 $N$ 号格子，输出-1。

【输入样例\#1】

```
9 3
0001000100
```

【输出样例\#1】

```
1 3 2 3
```

【样例\#1说明】

按 $1,3,2,3$ 的顺序扔出骰子的点数，高桥君会经过第 $1,4,6$ 格最终到达第 $9$ 格。

无法在 $3$ 次以内到达第 $9$ 格。 $1,3,2,3$ 是所有 $4$ 次到达第 $9$ 格的点数序列中，字典序最小的。

【数据说明】

 $1 \le N \le 10^5$ 

 $1 \le M \le 10^5$ 

 $S$ 长度为 $N+1$ ，只由字符'0'和'1'组成，保证 $S_0=0$ ， $S_N=0$ 。

# 题目解析

如果 $S$ 中存在连续的'1'组成的长度大于等于 $M$ 的区间，答案显然是-1。如果不存在，那么一定有路径。

我们将移动关系看成一个图，从第 $i$ 点到第 $i+1,i+2,\cdots,i+M$ 连边。问题变成求终点 $N$ 到其他各点最短路问题。因为边很多，直接用单源最短路算法会超时。记 $f[x]$ 为“从点 $x$ 出发到点 $N$ 的最短路长度”，那么
 $$f[x]=\min\{f[x+1],f[x+2],\cdots,f[x+M]\}+1$$
利用可以求区间最小值的数据结构（比如单调队列）就可以算出所有 $f$ 。（对于Gameover点或是超过 $N$ 的点， $f$ 的值设为无穷大）

# 另解

因为随着点编号 $x$ 增加， $f[x]$ 不会增加，利用这个性质。对每个 $d$ 记录“到点 $N$ 最短路长为 $d$ 的点中，编号最小的点”。
设 $idx[d]$ 表示到点 $N$ 的最短路长为 $d$ 的点中，编号最小的点。然后我们从大到小遍历所有点去求最短路。

对每个点 $i$ ，求出它到 $N$ 的最短路方法为：在 $idx$ 数组中，找到“使得点 $i$ 能走到点 $idx[d]$ 的最小的 $d$ ”，则点 $i$ 到 $N$ 的最短路长为 $d+1$ 。然后 $idx[d+1]$ 就可以暂时赋值为 $i$ （这里说“暂时”是因为后边可能有更小的 $i$ 会覆盖掉 $idx[d+1]$ ）。因为随着 $i$ 的减小，这个最小的 $d$ 不会减小，所以可以用尺取法。

求出所有最短路后，从点 $0$ 开始，每次移动到最短路减少的点中编号最小的点，就可以得到字典序最小的序列。

# 代码
```cpp
#include<cstdio>
#include<cstring>
#include<iostream>
#include<cmath>
#include<string>
#include<algorithm>
#include<vector>
#include<queue>
#include<map>
using namespace std;
typedef long long LL;
const int MR=1e5+10;
int n,m;
string s;
int idx[MR];
//idx[d]表示到点n的最短路长为d的点中，编号最小的点。
int main(){
    cin>>n>>m;
    cin>>s;
    memset(idx,-1,sizeof(idx));
    idx[0]=n;
    int d=0;
    for(int i=n-1;i>=0;i--){
        if(s[i]=='1') continue;
        for(;idx[d]!=-1;d++){
            //如果点i和idx[d]距离不超过m
            //到点n最短路长为d+1的点就暂定为i
            if(idx[d]-i<=m){
                idx[d+1]=i;
                break;
            }
        }
        //如果到这里发现idx[d]==-1
        //说明上面for循环里idx[d]-i<=m不成立
        //那么说明点i和后面的点距离超过m了
        if(idx[d]==-1){
            printf("-1\n");
            return 0;
        }
    }
    //最后倒着输出每步的间隔
    for(int k=d;k>=0;k--){
        printf("%d ",idx[k]-idx[k+1]);
    }
    printf("\n");

    return 0;
}

```

---

### 题解 5：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：Soviet_Onion（UID 1022744）
- 发布时间：2025-08-26 19:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rao3jcid

## [ABC146F] Sugoroku 题解
### Solution
一眼上去贪心或 DP。其实这道题也可以贪心，但是 DP 一般更容易想到。

状态非常容易设计。我们令 $f_i$ 表示走到 $i$ 需要的最少步数。转移也很简单，只需要令 $f_i \gets \displaystyle{\min_{j=i-m}^{i-1}f_j} +1$ 即可。

但是这样的复杂度为 $O(nm)$，不能通过。然后我们发现，这个找最小值的过程显然是可以用单调队列优化的。直接套板子即可。这是时间复杂度可优化至 $O(n)$。

最后记得初始化。如果 $s_i=1$，那么 $f_i=+\infty$，否则让 $f_i=0$。

~~没错就是这么简单。~~

接下来考虑如何输出方案。

这个也不太难想。我们像维护链表一样，给每个非 game-over 点维护一个 $prv_i$，表示 $i$ 点是由 $prv_i$ 点转移而来的。最后转移到 $n$ 点时直接向前跳即可。把找到的 $prv_i$ 倒序输出。

然后就结束了。
### [AC](https://atcoder.jp/contests/abc146/submissions/68704434) Code
```cpp
#include<bits/stdc++.h>
#define ll long long
#define endl '\n'
#define rep(a,b,c) for(int i=(a);i<=(b);i+=(c))
#define sync ios::sync_with_stdio(false),cin.tie(0),cout.tie(0)
using namespace std;
const int N=1e5+10;
string s;
stack<ll>stk;
ll dp[N],prv[N],n,m;
deque<ll>ikunTLE;
int main(){
	cin>>n>>m>>s;
	rep(1,m,1) dp[i]=1ll*(!(s[i]-'0'))*(1ll-1e9)+(ll)1e9; 
	rep(1,n,1){
		if(i>m){
			dp[i]=(s[i]-'0'?(ll)1e9:dp[ikunTLE.front()]+1ll);
			prv[i]=1ll*(s[i]-'0')*(-ikunTLE.front())+ikunTLE.front();
		}
		if(!ikunTLE.empty()&&ikunTLE.front()<=i-m) ikunTLE.pop_front();
		while(!ikunTLE.empty()&&dp[i]<dp[ikunTLE.back()]) ikunTLE.pop_back();
		ikunTLE.push_back(i);
	}
	if(dp[n]>=(ll)1e9) return cout<<-1<<endl,0;
	ll pos=n;
	while(pos>m){
		stk.push(pos-prv[pos]);
		pos=prv[pos];
	}
	cout<<pos<<" ";
	while(!stk.empty()){
		cout<<stk.top()<<" ";
		stk.pop();
	} 
	cout<<endl;
	return 0;
}
```

---

### 题解 6：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：longlong_int（UID 1059747）
- 发布时间：2025-08-24 20:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sjqtniaj

## 思路简述

从 $n$ 向 $1$ 走，每一步走自己能走到的且不会 Game Over 的最远的格子。

## 证明

容易看出，本题中跳的方向不影响。所以从 $0$ 向右跳到 $N$ 合法，从 $N$ 向左跳到 $0$ 也是合法的。

先证最优，后证字典序。

设在第 $k$ 个格子上能往前走到的最远处为 $d_k$。

如果在倒数第二步走到了 $k$，最优方案走的是 $k \to t \to N,t \neq d_k$。则易证 $t < d_k$。那么 $k \leftrightarrow d_k \leftrightarrow N$ 同样可走，其也是最优方案。倒数第三步的情况将倒数第二步情况中 $N$ 替换为 $d_k$ 即可。

接下来证字典序。这里将所有方案都写成从 $N$ 走到 $0$ 的形式，也就是第一步是从 $N$ 出发的，最后一步是在 $0$ 结束的。由于每次均按能走的最大值走，本方案倒数第二步走完后离 $0$ 的距离是所有最优方案中最小的，进而字典序最小。以此类推，如果有其它最优方案的倒数第二步结束后和本方案相同，其倒数第三步走的长度也会 $\geq$ 本方案（证法是将前面证明的 $0$ 全部换成 $d_0$，也就是其倒数第二步）。

## AC Code

```cpp
#include <bits/stdc++.h>
#define endl '\n'
#define debug(x) std::cout << #x << " = " << x << ", line " << __LINE__ << endl
#define debugerr(x) std::cerr << #x << " = " << x << ", line " << __LINE__ << endl
#define split() std::cerr << "------------------------------------ SPLIT LINE ------------------------------=------" << endl
typedef long long ll;

const int MOD = 1e9 + 7, N = 1e5 + 10;
int nxt[N];

ll qpow(ll a, ll b) { ll ans = 1; while (b) { if (b & 1) ans = ans * a % MOD; a = a * a % MOD; b >>= 1; } return ans; }

ll read() {
	ll res = 0, f = 1;
	char ch = getchar();
	while (ch < '0' || ch > '9') { if (ch == '-') f = -f; ch = getchar(); }
	while (ch >= '0' && ch <= '9') { res = res * 10 + ch - 48; ch = getchar(); }
	return res * f;
}

std::string readstr() {
	char ch = getchar();
	std::string ret;
	while (!(33 <= ch && ch <= 127)) { ch = getchar(); }
	while (33 <= ch && ch <= 127) { ret += ch; ch = getchar(); }
	return ret;
}

char readch() {
	char ch = getchar();
	while (!(33 <= ch && ch <= 127)) { ch = getchar(); }
	return ch;
}

void write(ll x) {
	if (x < 0) { putchar('-'); x = -x; }
	if (x < 10) { putchar(x + 48); return; }
	write(x / 10); putchar(x % 10 + 48); return;
}

void writestr(std::string x) {
	for (char ch : x) putchar(ch);
	return;
}

void writeln(ll x) {
	write(x);
	putchar('\n');
}

void writeln(std::string x) {
	writestr(x);
	putchar('\n');
}

void solve() {
	int n = read(), m = read();
	std::string s = readstr();
	int pre = 0x3f3f3f3f;
	for (int i = n; i >= 0; i--) {
		if (s[i] == 48) pre = i;
		nxt[i] = pre;
		// debugerr(nxt[i]);
	}
	
	std::vector<int> ans;
	int i = n;
	while (i >= 0) {
		int p = nxt[std::max(i - m, 0)];
		if (i - m >= 0 && p == i) {
			writeln(-1);
			return;
		} else if (p == i && i == 0) {
			break;
		} else {
			ans.push_back(i - p);
			i = p;
		}
		// debugerr(1 + 1);
	}
	std::reverse(ans.begin(), ans.end());
	for (int i : ans) { write(i); putchar(' '); }
}

int main() {
    // clock(); 
	// freopen(".in", "r", stdin); 
	// freopen(".out", "w", stdout);
	int t = 1;
	// std::cin >> t;
	while (t--) solve();
	// std::cerr << clock() << endl;
	return 0;
}
```

---

### 题解 7：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：easy42（UID 1380111）
- 发布时间：2025-01-18 19:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eq903hne

### 思路
如果这题只是要求最少的步数，应该怎么做？

很明显，可以用贪心，特别简单。

答案要求输出最小步数中字典序最小的方案。我们知道，步数最小需要每一步尽量大，直接模拟即可。

但是这种方法求出的字典序肯定是最大的，但题目要求的是字典序最小。

所以我们想“正难则反”，采用**倒序枚举**，这样，就可以求出字典序肯定是最小的了。

注意：可以用栈来存储。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
char s[100005];
stack<int>st;
int main(){
	cin>>n>>m>>s;
	int l=n;
	bool flag=true;
	while(l>0){
		int w=max(0,l-m);
		while(s[w]=='1') w++;
		if(l==w){
			flag=false;
			break;
		}
		st.push(l-w);
		l=w;
	}
	if(!flag) cout<<-1;
	else{
		while(!st.empty()){
			cout<<st.top()<<" ",st.pop();
		}
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：Dizha（UID 1087779）
- 发布时间：2024-06-07 13:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/78uy0irz

[题目传送门](https://www.luogu.com.cn/problem/AT_abc146_f)

### 24/6/13 修改了一些错误。

让我们把问题简化一下：高桥君可以任意选择在 $1\sim m$ 间的前进步数，问如何在**不走到障碍物**的情况下从$0$ 点走到点 $n$。

这题可以想出是动规，但数据范围又把我暴力动规的想法打了回去。$n,m\lt10^{5}$ 的范围，两重循环必 T 无疑。

但这时候可以引入一个叫做[单调队列](https://oi-wiki.org/ds/monotonous-queue/)的东西，这个数据结构可以在 $O(n)$ 的时间复杂度中求区间最值。

然后推动规方程：每一个点应均可以由它的前 $m$ 个点得来，所以易得方程： 

$$dp_i=\min(dp_j+1)$$

其中 $i,j$ 均不为 gameover 点，且 $i-m\lt j\lt i$。

解决完动规部分，我们应该要考虑输出路径了。

我们可以先考虑正推，对于每一个 $dp_i$，找到一个 $k$，使 $i< k< \min(i+m,n)$，$dp_k=dp_i+1$，输出路径长度 $k-i$，然后把每一次的 $i$ 赋值为 $k$。这样确实可以得到一个最短路径，但这样会导致每一次投掷步数最大，也就是字典序最大。题目要求字典序最小，所以正推相对会比较难麻烦。

所以我们考虑倒着来。对于每一个 $dp_i$，找到一个 $k$，使 $i> k>\min(i-m,0)$，$dp_k=dp_i+1$，其余操作同上。

这样不仅能找到最小路径，也能保证字典序的最小。

AC Coding:
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=1e6+7,inf=9187201950435737471;
ll n,m,f[N],ans[N],l;
string mp;
deque<ll>dq;
int main(){
	memset(f,127,sizeof(f));
	f[0]=0;
	scanf("%lld%lld",&n,&m);
	cin>>mp;
	dq.push_back(0);
	for(ll i=1;i<=n;i++){
		if(mp[i]=='1')continue;
		while(!dq.empty()&&dq.back()<i-m)dq.pop_back();
		if(!dq.empty())f[i]=min(f[i],f[dq.back()]+1);
		while(!dq.empty()&&f[dq.front()]>f[i])dq.pop_front();
		dq.push_front(i);
	}
	if(f[n]==inf){
		printf("-1\n");
		return 0;
	}
	for(ll i=n;i>0;){
		ll t;
		for(ll j=m;j>=1;j--){
			if(i-j<0)continue;
			if(f[i-j]==f[i]-1){
				t=j;
				break;
			}
		}
		i-=t;
		ans[++l]=t; 
	}
	for(ll i=l;i>=1;i--)printf("%lld ",ans[i]);
	return 0;
}
```

---

### 题解 9：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：Rubicone（UID 1006159）
- 发布时间：2024-06-07 13:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qy4oqccf

[题目传送门](https://www.luogu.com.cn/problem/AT_abc146_f)

比较简单的线性 DP，方程很好推，关键在于输出字典序最小的路径。

显然，每两个值不一样的 $f_i$ 之间都可以构成一条路径，所以我们找字典序最下的路径就是找每个 $i$ 尽量前且 $f_i$ 互不相同的路径，但是并不能正推，因为无法确定是否会到终点，所以要倒推。

数据较水，实测不用单调队列优化也能对。

```
#include<bits/stdc++.h>
using namespace std;
int n,m,dp[100010],ans[100010];
string s;
signed main()
{
	scanf("%d %d",bitand n,bitand m);
	cin>>s;
	dp[0]=0;
	for(int i=1;i<=n;i++)
	{
		dp[i]=2147483646;
		if(s[i]=='1')continue;
		for(int j=i-1;j>=max(0,i-m);j--)
		{
			dp[i]=min(dp[i],dp[j]+1);
		}
	}
	if(dp[n]==2147483646)
	{
		printf("-1");
		return 0;
	}
	int k=n;
	for(int i=dp[n];i>=1;i--)
	{
		for(int j=max(k-m,0);j<k;j++)
		{
			if(dp[j]==dp[k]-1)
			{
				ans[i]=k-j;
				k=j;
				break;
			}
		}
	}
	for(int i=1;i<=dp[n];i++)printf("%d ",ans[i]);
	return 0;
}
```

---

### 题解 10：题解：AT_abc146_f [ABC146F] Sugoroku

- 作者：xukehg（UID 773878）
- 发布时间：2024-05-17 17:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6x9tay39

直接从 $1$ 跳到 $n$ 不太好想，考虑反过来，从 $n$ 跳到 $1$。

因为我们要让跳的次数尽量少，因此每一步都尽可能跳最远。我们可以倒序遍历数组，记录上一个 $0$ 的位置 $last$，如果这个点是 $0$，$last$ 更新为 $i$。记录一个 $num$ 数组存上一个 $0$ 的位置，则遍历时当时的 $last$ 就是 $num_i$。然后贪心的从 $n$ 往 $1$ 跳，每次跳 $num_{j - m}$ 就可以了。若遇到 $num_{j - m} \leq j$，则无解。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;

int n,m;
string s;
int a[N],num[N];
int main(){
	cin >> n >> m >> s;
	for (int i = 0;i <= n;i++) a[i] = s[i] - '0';
	int last = n;
	for (int i = n;i >= 0;i--){
		if (a[i] == 0){
			num[i] = i;
			last = i;
		}
		else num[i] = last;
	}
	int j = n,cnt = 0;
	vector<int> v;
	while (j > 0){
		if (j < m){
			v.push_back(j);
			cnt++;
			break;
		}
		if (num[j - m] == j){
			cout << -1 << endl;
			return 0;
		}
		v.push_back(j - num[j - m]);
		j = num[j - m];
		cnt++;
	}
	for (int i = v.size() - 1;i >= 0;i--) cout << v[i] << " ";
}
```

---

### 题解 11：题解 AT5244 【[ABC146F] Sugoroku】

- 作者：phigy（UID 115359）
- 发布时间：2021-01-10 11:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/14z3h30q

题目大意是说开始从 $1$ 号位置每次能跳到 $i+k(0<k<=m)$ 。

不能调到为 $1$ 的地方 。

怎么跳完步数最少，字典序最小 。

设 $dp[i]$ 表示跳到 $i$ 的步数 。

若 $s[i]!=1$ 则 $dp[i]= min(dp[j])(i-j<=m)+1$ 。

若 $s[i]=1$ 则 $dp[i]= -99999999$ (不可能到) 。

显然枚举 $j$ 的复杂度是 $O(nm)$

可以维护一个 $j$ 递增 $dp[j]$ 递增的单调队列。

每次取堆头将复杂度降至 $O(n)$。

再用数组 $fa[i]$ 记录从哪里跳到 $i$ 步数最少。

最后从 $fa[n]$ 开始往回记录跳的位置差最终输出。

因为单调队列的逐渐增加性质每次选取跳的步数一定是字典序最小的 。

---

### 题解 12：AT_abc146_f题解

- 作者：kinglf（UID 959185）
- 发布时间：2023-11-29 13:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e94349y9

[题目传送门](https://www.luogu.com.cn/problem/AT_abc146_f)
### 题目解析：
      答案要求输出最小步数中字典序最小的方案。我们知道，步数最小需要每一步尽量大，所以可以得出一下程序：
### 代码：
```c
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=1e5+10;
ll n,m,top,t,a[N],stk[N];
char c;
int main(){
	scanf ("%lld%lld\n",&n,&m);
	for (ll i=0;i<=n;i++){
		scanf ("%c",&c);
		a[i]=c-'0';
	}
	if (a[0]==1){
		printf ("-1");
		return 0;//防止初始位置为 1 
	}
	for (ll i=0;i<n;){
		ll op=-1;//标记是否能跳 
		for (ll j=min(i+m,n);j>i;j--)//min的作用是防止下标越界 
			if (a[j]==0){
				stk[++top]=j-i;
				i=j;
				op=1;//标记为可跳 
				break;
			}
		if (op==-1){
			printf ("-1");
			return 0;//跳不了输出 -1 
		}
	}
	for (ll i=1;i<=top;i++)
		printf ("%lld ",stk[i]);

	return 0;
}
```
但是，这种做法肯定是不能 AC 的，因为输出的是字典序最大的方案，而不是题目所要求的字典序最小。
# 正确思路：
	由最小步数和字典序最小，由前面的步数要尽量小但总步数要尽量大，可以推断，后面的步数要尽量大，那为什么不从后往前模拟呢？
    
由此，得出以下代码：
```c
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=1e5+10;
ll n,m,top,t,a[N],stk[N];
char c;
int main(){
	scanf ("%lld%lld\n",&n,&m);
	for (ll i=0;i<=n;i++){
		scanf ("%c",&c);
		a[i]=c-'0';
	}
	t=n;//从后往前跳 
	if (a[t]==1){ 
		printf ("-1");
		return 0;//防止终点为-1 
	}
	while (t!=0){
		ll u=-1;
		for (ll i=max(t-m,0ll);i<t;i++){
			if (a[i]==0){
				u=i;//标记为可跳 
				stk[++top]=t-i; 
				break;
			}
		}
		if (u==-1){
			printf ("-1");
			return 0;//不可跳就退出 
		}
		t=u;
	}
	for (ll i=top;i>=1;i--){
		printf ("%lld ",stk[i]);
	}

	return 0;
}

```

---

