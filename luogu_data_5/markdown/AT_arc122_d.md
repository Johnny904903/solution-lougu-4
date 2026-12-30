# AT_arc122_d [ARC122D] XOR Game

- 难度：提高+/省选−（difficulty=5）
- 标签：博弈论, 字典树 Trie
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc122_d

## 题目描述

黑板上写有 $2N$ 个整数，其中第 $i$ 个整数为 $A_i$。

Alice 和 Bob 进行一场游戏。游戏共进行 $N$ 轮，每一轮进行如下操作：

- 首先，Alice 从黑板上选择一个整数并将其擦除。设被选中的整数为 $x$。
- 接着，Bob 从黑板上选择一个整数并将其擦除。设被选中的整数为 $y$。
- 将 $x\ \oplus\ y$ 的值记录在笔记本上。这里的 $\oplus$ 表示按位异或运算。

最终，黑板上的所有整数都会被擦除，笔记本上会记录下 $N$ 个整数。游戏的得分为笔记本上记录的整数中的最大值。Alice 的目标是最大化得分，Bob 的目标是最小化得分。请你求出当双方都采取最优策略时，游戏的得分是多少。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $A_1$ $A_2$ $\cdots$ $A_{2N}$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
2
0 1 3 5
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
2
0 0 0 0
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10
974654030 99760550 750234695 255777344 907989127 917878091 818948631 690392797 579845317 549202360 511962375 203530861 491981716 64663831 561104719 541423175 301832976 252317904 471905694 350223945
```

### 样例输出 #3

```text
268507123
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $0 \leq A_i < 2^{30}$
- 输入的所有值均为整数

### 样例解释 1

例如，游戏可能按如下方式进行。注意，这种进行方式不一定是最优的。

- 第 $1$ 轮：
    - Alice 选择 $A_1=0$。
    - Bob 选择 $A_3=3$。
    - 在笔记本上记录 $0\ \oplus\ 3=3$。
- 第 $2$ 轮：
    - Alice 选择 $A_4=5$。
    - Bob 选择 $A_2=1$。
    - 在笔记本上记录 $5\ \oplus\ 1=4$。
- 游戏得分为 $\max(3,4)=4$。

由 ChatGPT 4.1 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：sky_cyh（UID 1761509）
- 发布时间：2025-08-19 09:35
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/u8ncxahx

非常妙的一道题。

以下记 Alice 为甲，Bob 为乙。

由于乙足够聪明，那么乙一定预先知道最优解。

那么在博弈的过程中，甲选一个数，乙必定能选出那个与它对应的使答案最优的那个数，所以甲是完全被动的，甲选了什么并不重要，问题可以转化为：

将 $2\times n$ 个数两两分组，问如何分组才能使每组的异或和的最大值最小。

可能大家看到这会想到二分，但无法写出验证的函数，所以不行。

换一种思路，由于异或是在二进制位上运算的，所以我们不妨从高到低进行贪心，尽量使高位为零，这样答案最小。

考虑在一个大小为 $k$ 的集合中当前位为 $1$ 的数集合是 $v_1$，其余的数的集合是 $v_2$，设 $v_1$ 的大小是 $x$，分类讨论。

1. 若 $x$ 和 $k-x$ 都为偶数，这些数都可以两两配对，那么乙一定可以让这一位为 $0$，那么分成在 $v_1$ 中两两配对和在 $v_2$ 中两两配对这两个子问题再取最大值即可。

2. 若 $x$ 和 $k-x$ 都为奇数，那么在最后一次甲选之后，乙无法选出跟甲选的这个数在同一个集合中的数，所以这一位只能为 $1$。这时乙的最优策略就是做到仅有一对数在这一位上异或和为 $1$，而剩余的数都可以通过两两匹配而消掉这一位。且乙选出来的这对数必定是 $v_1$ 和 $v_2$ 集合中各选一个数的异或和最小值，这时其余的数两两异或和一定不如这对数大，所以我们只需要求出在这两个集合中怎样分别选出一个数才能使答案最小，然后直接返回即可。

对于“求在两个集合中怎样分别选出一个数才能使答案最小”这个问题，可以使用字典树解决。

具体的：

先将 $v_1$ 中的数插入到一个二进制字典树里，对于每一个 $v_2$ 中的数，在这个字典树中从高位到低位遍历，如果有这一位跟它相同的数，就优先走这一条路径，否则走另一条路径，异或值加上 $2^{dep}$。就这样递归处理，最后取最小值就行了。

注意事项：由于 $2^{30}$ 有可能超过 $10^9$，所以这里变量初始化要写 $10^{18}$，我就因为这个调了很久。


代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[1000010];
int trie[10000010][2],cnt;
int rt;
void insert(int dep,int mask) {
	if(dep<0) return ;
	int i=!!(mask&(1<<dep));
	if(!trie[rt][i]) trie[rt][i]=++cnt;
	rt=trie[rt][i];
	insert(dep-1,mask);
}
int query(int dep,int mask) {
	if(dep<0) return 0;
	int i=!!(mask&(1<<dep));
	if(trie[rt][i]) {
		rt=trie[rt][i];
		return query(dep-1,mask);
	} else {
		rt=trie[rt][(i+1)%2];
		return query(dep-1,mask)+(1<<dep);
	}
}
int dfs(int dep,vector<int>v) {
	if(dep<0||v.empty()) return 0;
	vector<int>v1,v2;
	for(int i=0; i<v.size(); i++) {
		if(v[i]&(1<<dep)) v1.push_back(v[i]);
		else v2.push_back(v[i]); 
	}
	if(!(v1.size()%2)) {
		return max(dfs(dep-1,v1),dfs(dep-1,v2));
	}
	for(int i=0; i<=cnt; i++) trie[i][0]=trie[i][1]=0;
	cnt=0;
	int res=2e9;
	for(int i=0; i<v2.size(); i++) {
		rt=0;
		insert(30,v2[i]);
	}
	for(int i=0; i<v1.size(); i++) {
		rt=0;
		res=min(res,query(30,v1[i]));
	}
	return res;
}
int main() {
	cin>>n;
	vector<int>v;
	for(int i=1; i<=2*n; i++) {
		cin>>a[i];
		v.push_back(a[i]);
	}
	int ans;
	ans=dfs(30,v);
	cout<<ans;
	return 0;
}
```

---

### 题解 2：ARC122D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-01 22:19
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/h3fxgluu

从高到低按位考虑。

设当前位有 $k$ 个 $1$。

- 如果 $k \bmod 2 = 0$，这意味着 Alice 如果选了一个数，Bob 可以选相同的数。发现可以分成 $(0,0),(1,1)$ 两组，递归下去即可。
- 如果 $k \bmod 2 = 1$，意味着答案这一位一定是 $1$（因为无论如何都不能消除贡献）。此时 Bob 可以做到有且仅有一对数异或和在这一位是 $1$，于是我们需要查两两异或和最小值，这个随便 01Trie 做一下即可。

递归复杂度 $O(n \log V)$，01Trie 复杂度 $O(n \log V)$，总时间复杂度 $O(n \log V)$。

[code](https://atcoder.jp/contests/arc122/submissions/41102019)

---

### 题解 3：AT_ARC122_D 题解

- 作者：wjh213（UID 632359）
- 发布时间：2024-03-01 13:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/mcnvy25y

因为在 Alice 选择任意一个数后，Bob 总能选出他想与 Alice 选的数匹配的数，那么 Alice 无论选哪个数都不会影响到最终的结果。所以这道题实质是希望我们将 $2n$ 个数每两两为一组，求出如何分组才能让所有组分别异或后的最大值最小。

对于涉及到异或的问题，可以尝试使用 01-Trie 去解决。

为了让最大值最小，我们可以尝试将所有数二进制分解，从最高位向最低位进行贪心，使高位尽可能为 $0$。

我们发现如果所有数在某一位上 $0$ 的个数和 $1$ 的个数都是偶数（显然只能两个同时是偶数或者同时是奇数），那么这一位一定可以被消掉，所以可以将原集合 $S$ 按照这一位是 $0/1$ 将原集合划分为 $S_0/S_1$，分别递归进入下一位解决。也就是假如我们设现在是第 $k$ 位，设 $f(S,k)$ 可以求出 $S$ 集合两两匹配最小值，那么

$$
f(S,k)=\max(f(S_0,k-1),f(S_1,k-1))
$$

边界条件为当 $S$ 为空集或者 $k< 0$ 时返回 $0$。

如果所有数在某一位上 $0$ 的个数和 $1$ 的个数都是奇数，我们可以找到一个该位是 $0$ 的数和该位是 $1$ 的数，把它们分到一组，求出异或后答案，而剩余的数通过类似上面的方法一定可以通过异或消掉这一位。也就是说我们单独选出来的这一组一定是异或最大值，则我们不需要继续往下递归，只需要想办法让我们从 $S_0$ 和 $S_1$ 中分别挑出来的数异或后的值尽可能小。

这可以简单的通过 01-Trie 解决，我们将 $S_0$ 的所有元素加入 Trie 中，遍历 $S_1$ 贪心在 Trie 中从高位往低位寻找即可。

由于一个元素在整个过程中总共只会被加入 Trie 一次（因为不需要继续向下递归），所以使用 Trie 的复杂度为 $O(n\log{a_{max}})$，递归一共有 $\log {a_{max}}$ 层，则递归复杂度为 $O(n\log{a_{max}})$，总复杂度为 $O(n\log{a_{max}})$。

```c++
#include<bits/stdc++.h>
using namespace std;
int const INF=0x7fffffff;
bool st;
struct trie{
	int T[(int)7e6][2],cnt=0;
	void init(){
		for(int i=0;i<=cnt;i++){
			T[i][0]=T[i][1]=0;
		}
		cnt=0;
	}
	void add(int tp,int dep=29,int ind=0){
		if(dep<0)return;
		if((1<<dep)&tp){
			if(!T[ind][1])T[ind][1]=++cnt;
			add(tp,dep-1,T[ind][1]);
		}else{
			if(!T[ind][0])T[ind][0]=++cnt;
			add(tp,dep-1,T[ind][0]);
		}
		return;
	}
	int find(int tp,int dep=29,int ind=0){
		if(dep<0)return 0;
		int nxt=(1<<dep)&tp?1:0;
		if(T[ind][nxt]){
			return find(tp,dep-1,T[ind][nxt]);
		}else{
			return find(tp,dep-1,T[ind][1^nxt])+(1<<dep);
		}
	}
}T;
int solve(vector<int> V,int dep){
	if(dep<0||V.empty())return 0;
	vector<int> V0,V1;
	for(auto it:V){
		if((1<<dep)&it){
			V1.push_back(it);
		}else V0.push_back(it);
	}
	if(V1.size()%2==0){
		int ans=max(solve(V0,dep-1),solve(V1,dep-1));
		return ans;
	}
	T.init();
	for(auto it:V0){
		T.add(it);
	}
	int ans=INF;
	for(auto it:V1){
		ans=min(ans,T.find(it));
	}
	return ans;
}
bool ed;
signed main(){
	cerr<<(&ed-&st)/1024.0/1024.0;
	int n;
	cin>>n;
	vector<int> V;
	for(int i=1;i<=2*n;i++){
		int tp;
		cin>>tp;
		V.push_back(tp);
	}
	cout<<solve(V,29);
	return 0;
}
```

---

### 题解 4：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：__ACat__（UID 1372804）
- 发布时间：2025-10-21 11:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o9xqeuta

# 题目大意
有 $n$ 个数，Alice 每次选择一个数并删掉，接着 Bob 选择一个数并删掉，并将两个数异或起来写在本子上，最终本子上的最大值就是最终的得分。

Alice 的目标是最大化得分，Bob 的目标是最小化得分。
当双方都采取最优策略时，求游戏的最终得分为多少。

# 分析
我们发现这个 Alice 没用，因为最终每个数肯定是和另一个数一一匹配的，那么 Bob 只需当 Alice 选出一个数后再根据自己的最优匹配方案匹配方案选择另一个数与其匹配即可。

所以问题就变成了把每个数一一匹配，使每一个匹配对的异或和的最大值最小。

这个有关异或，所以我们就按位考虑,先考虑只有一位时，设 $cnt_0$ 表示有 $cnt_0$ 个 $0$，$cnt_1$ 表示有 $cnt_1$ 个 $1$，当 $cnt_0,cnt_1$ 都为偶数时，$cnt_1$ 个 $1$ 可以自己内部匹配完，那么答案就为 $1$，当 $cnt_0,cnt_1$ 为奇数时，那么 $cnt_1$ 个 $1$ 内部匹配不完，会多出 $1$ 个 $1$ 得和 $0$ 匹配，那么答案就为 $1$。

把这个扩展到更多位上，从高位开始匹配，当我们在第 $s$ 位上匹配时，同样如果第 $i$ 位 $cnt_0$ 个 $0$，$cnt_1$ 个 $1$，且 $cnt_0$ 和 $cnt_1$ 都有偶数个，那么就让 $0,1$ 的内部分别递归分配取最大值，如果 $cnt_0,cnt_1$ 都为奇数，那么答案这位无论怎么分配都为 $1$，所以我们要从第 $i$ 位为 $0$ 的数和第 $i$ 位为 $1$ 的数中分别选出一个数，让这两个数匹配，使这两个数异或和最小。为什么不用管其他的呢？其它内部匹配，又因为内部匹配的最大值不可能大于匹配的这对，所以不用管。

具体实现就是设计一个 $dfs_{i,v}$ 表示考虑第 $i$ 位，给数组 $v$ 里的数分配，最小的匹配方案的值为多少，递归时把第 $i$ 位为 $0$ 的分配到数组 $L$ 去，把第 $i$ 位为 $1$ 的分配到数组 $R$ 去，然后取 $\max(dfs_{i-1,L},dfs_{i-1,R})$。

$cnt0$ 和 $cnt1$ 为奇数时，要选两个数，暴力要 $O(n^2)$，不可取。这时就需要**字典树**了，先把 $0$ 的放入字典树，然后再把 $1$ 的一个一个查询，取最小值就可以返回了。

[什么？！你不会字典树！点这里](https://www.luogu.com.cn/problem/P8306)

每个数最多会放进字典树或查询一遍，所以字典树插入和查询共 $n$ 遍，字典树时间复杂度为 $O(\log_2V)$，所以这里的时间复杂度为 $O(n\log_2n)$，**dfs** 部分最多遍历 $log_2V$ 层，每层要算 $cnt_0$ 和 $cnt_1$ 所以 **dfs** 部分时间复杂度为 $O(n\log_2V)$。

故最终时间复杂度为 $O(n\log_2V)$。
# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+100,oo=0x7f7f7f7f;
int id,t,n,tot;
int tree[30*N][2];
vector<int> v;
void clear(int x){
	tree[x][0]=tree[x][1]=-1;
}
void add(int x){
	int p=0;
	for(int i=30;i>=0;i--){
		int bit=((x>>i)&1);
		if(tree[p][bit]==-1)
			++tot,clear(tot),tree[p][bit]=tot;
		p=tree[p][bit];
	}
}
int ask(int x){
	int p=0,res=0;
	for(int i=30;i>=0;i--){
		int bit=(x>>i&1);
		if(tree[p][bit]==-1)
			bit^=1;
		res|=bit*(1<<i);
		p=tree[p][bit];
	}
//	cout<<"#"<<res<<endl;
	return res^x;
}
int dfs(int u,vector<int> &v){
	if(u<0||!v.size()) return 0;
	vector<int> A,B;
	for(int it:v){
		if((it>>u)&1) B.push_back(it);
		else A.push_back(it);
	}
//	cout<<u<<endl;
//	for(int it:A) cout<<it<<" ";
//	cout<<endl;
//	for(int it:B) cout<<it<<" ";
//	cout<<endl;
	if(A.size()%2==0){
		return max(dfs(u-1,A),dfs(u-1,B));
	}else{
		tot=0; clear(0);
		int res=oo;
		for(int it:A) add(it);
		for(int it:B) res=min(res,ask(it));
		return res;
	}
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    cin>>t;
    while(t--){
		cin>>n;
		v.clear();
		for(int i=1;i<=2*n;i++){
			int x; cin>>x;
			v.push_back(x);
		}
		sort(v.begin(),v.end());
	    cout<<dfs(30,v)<<"\n";
    }
    return 0;
}
```

---

### 题解 5：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-08-19 09:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xgnd87mq

这道题一眼看上去是博弈论，但其实不是。因为对于任何选择，每一组都有两个数。当 Alice 选择某一组的其中一个数时，Bob 一定可以选择对应的另外一个数。所以 Alice 怎么选根本不重要，Bob 占据绝对主动，**一定可以最小化答案**。所以我们可以转化题意：对于 $2N$ 个数，求一种两两分组的方案使每组数异或的最大值最小。

所以我们考虑贪心。如果能使答案的高位从 $1$ 变成 $0$，那么低位是不是更优就不重要了。贪心的目的就是晚让最高位出现 $1$。

考虑当我们处理到第 $i$ 位时，第 $i$ 位为 $1$ 的数有 $m$ 个，为 $0$ 的数有 $n$ 个。有两种情况：同奇，同偶。（下文会说明为什么不会出现一奇一偶）

1. 同偶：  
   为了让第 $i$ 位为 $0$，我们把 $1$ 的数两两分组，$0$ 的数两两分组，再传到下一位（可以用 vector）。等等，这不就是 DFS 吗？是的，没错！注意，此时保证了下一层的数的数量仍为偶数。返回值就是下层两个 DFS 的较大值。

2. 同奇：  
  此时，无论如何也避免不了这一位是 $1$。我们就要想办法，在这一位为 $0$ 和 $1$ 的数中各选一个，使异或后最小。为什么？因为只有它这一位是 $1$，一定最大，后面的都不重要了，也不用继续 DFS 了，可以返回当前的最小值。具体实现后面再说。


发现没有？同奇不用 DFS，同偶后 DFS 还是偶数，所以只有这两种情况，**不会有一奇一偶的情况出现**。前文的结论得到证实。

好了，现在只需要解决在同奇情况下如何使异或后最小。这可以用 01 Trie 解决。先将第 $i$ 位全是 $0$ 的放进字典树，在对于每个第 $i$ 位是 $1$ 的数找最小值。具体地，有与当前第 $j$ 位相同的儿子就往下走，否则另一条路径，异或值加上 $2^{j}$，$j$ 就是位数，走到最后一位得到最小值。

相信能看题解看到最后的大佬们一定非常有实力了，能够轻松写出代码。~~所以我还是放代码。~~

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define yes puts("Yes");
#define no puts("No");
using namespace std;
const int N=4e5+1;
int n;
int a[N];
vector<int> v;
int idx,ch[N*30][2];
void insert(int p){
	int now=0;
	for(int i=30;i>=0;i--){
		if(ch[now][!!((1<<i)&p)]){
			now=ch[now][!!((1<<i)&p)];
		}
		else{
			ch[now][!!((1<<i)&p)]=++idx;
			now=idx;
		}
	}
	return;
}
int query(int p){
	int now=0,res=0;
	for(int i=30;i>=0;i--){
		if(ch[now][!!((1<<i)&p)]){
			now=ch[now][!!((1<<i)&p)];
		}
		else{
			now=ch[now][1^(!!((1<<i)&p))];
			res+=(1<<i);
		}
	}
	return res;
}
int dfs(int dep,vector<int> v){
	if(dep<0||v.empty()) return 0;
	vector<int> v0,v1;
	v0.clear();
	v1.clear();
	for(int i:v){
		if((1<<dep)&i){
			v1.push_back(i);
		}
		else{
			v0.push_back(i);
		}
	}
	if(v0.size()%2==0&&v1 .size()%2==0){
		return max(dfs(dep-1,v0),dfs(dep-1,v1));
	}
	for(int i=0;i<=idx;i++){
		ch[i][0]=ch[i][1]=0;
	}
	idx=0;
	for(int i:v0){
		insert(i);
	}
	int res=INT_MAX;
	for(int i:v1){
		res=min(res,query(i)); 
	}
	return res;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=2*n;i++){
		scanf("%d",a+i);
		v.push_back(a[i]);
	}
	printf("%d\n",dfs(30,v));
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/arc122/submissions/68648705)。

---

### 题解 6：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：Mirasycle（UID 502949）
- 发布时间：2024-10-18 08:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/83g2mqwh

最大/小化异或值，显然是从高到低位贪心考虑，而不是按照博弈顺序进行考虑。

其实 Bob 占据绝对主动的，也就是应该是 Bob 在游戏开始前就会想好，Alice 每次出哪个数，他就会拿哪个数来应对。

假设从高到低考虑到了第 $z$ 位。思考什么时候这一位 Bob 可以做到 $0$。如果这一位有偶数个 $1$，那么 Bob 是可以做到为 $1$ 的，因为所有有 $1$ 的数可以两两配对。如果有奇数个 $1$，那么是可以做到为 $1$ 的。

下面我们需要确定后面的位，对于第一种情况，如果 Alice 选 $1$，那么 Bob 选 $1$。如果 Alice 选 $0$，Bob 也应该跟着选 $0$。于是此时根据这一位是 $0$ 还是 $1$，分裂成两个集合，后续的操作只能在集合内部进行，对于两个结果应该取 $\max$，因为 Alice 可以选择到 $1$ 集合还是 $0$ 集合。

对于第二种情况，Alice 的策略已经确定，就是选一个当前位带 $1$ 的数，而且在所有一对数中也只有 Bob 选 $0$ 才可能产生最终贡献，所以 Bob 要在 $0$ 集合中选择一个数使得和 $1$ 集合中的数异或的最小值最小，直接字典树即可。

时间复杂度 $O(n\log n)$。

---

### 题解 7：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：SleepinGod（UID 661573）
- 发布时间：2026-03-25 17:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lo4wmgwc

可以发现 Bob 是可以控制哪两个数进行匹配的，故问题可以转换为两两匹配，异或的最大值的最小值是多少。考虑位数**从高位到低位**进行贪心。在 01Trie 上遍历，现在假设前面 $i-1$ 位都可以做到两两匹配异或为0，若第 $i$ 位不能使得两两匹配后为0，那么当前仅当它的左儿子的个数为奇数，右儿子的个数为奇数，它们无法再进行内部消化，故我们的问题变为从两个集合中各选一个数，求它们的异或最小值很显然用 01Trie 可以解决，世界复杂度为 $O(N \log V)$

---

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 4e5 + 5;

int n, a[N], tot = 1, tr[N * 31][2], dep[N * 31], siz[N * 31], ans;

void add(int x) {
  int p = 1;
  for (int i = 30; i >= 0; i--) {
    int o = (x >> i) & 1;
    if (!tr[p][o]) {
      tr[p][o] = ++tot;
    }
    dep[tr[p][o]] = i;
    p = tr[p][o];
    siz[p]++;
  }
}

int query(int x, int p) {
  int ans = 0;
  for (int i = dep[p] - 1; i >= 0; i--) {
    int o = (x >> i) & 1;
    if (tr[p][o]) {
      p = tr[p][o];
    } else {
      p = tr[p][!o];
      ans += (1 << i);
    }
  }
  return ans;
}

void Dfs(int i, int p, int o) {
  if (dep[i] == 0) {
    ans = min(ans, (1 << dep[p]) + query(o, p));
    return;
  }
  if (tr[i][0]) {
    Dfs(tr[i][0], p, o);
  } 
  if (tr[i][1]) {
    Dfs(tr[i][1], p, o + (1 << dep[tr[i][1]]));
  }
}

int sum;

void D(int x) {
  if (x == 0) {
    return;
  }
  int l = tr[x][0], r = tr[x][1];
  if (siz[l] % 2 == 0) {
    D(l), D(r);
    return;
  }
  ans = 2e9;
  Dfs(l, r, 0);
  sum = max(sum, ans);
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(0), cout.tie(0);
  cin >> n;
  n *= 2;
  for (int i = 1; i <= n; i++) {
    cin >> a[i];
    add(a[i]);
  }
  D(1);
  cout << sum;
  return 0;
}

---

### 题解 8：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2026-03-23 11:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tmoftmwy

感觉是比较套路的题？注意到问题可以转化为把 $2n$ 个数分成 $n$ 个二元组，使得每个二元组内两个数的异或的最大值最小。套路的从二进制的高位开始向低位考虑：

+ 若当前位上有偶数个数二进制表示为 $1$，则显然可以贪心的两两分组使得 $1$ 和 $1$ 分组 $0$ 和 $0$ 分组，因此直接按二进制 $0,1$ 分为两组然后分别递归处理即可。
+ 若当前位上有奇数个数二进制表示为 $1$，则必然需要找恰好一组数使得其中一个数二进制表示为 $1$，另一个数二进制表示为 $0$。直接贪心的找出一组异或最小的数，可以证明这个贪心策略正确。用 01-Trie 维护信息，时间复杂度为 $O(n\log V)$ 可以通过该题。

```cpp line-numbers
namespace Loyalty
{
    inline void init() {}
    struct Node
    {
    	int ne[2], cnt;
    	inline Node() { ne[0] = ne[1] = cnt = 0; }
	} tree[200010 * 30];
	int idx = 1;
	inline void ins(int x)
	{
		int now = 1;
		for (int i = 29; ~i; --i)
		{
			++tree[now].cnt;
			if (!tree[now].ne[x >> i & 1])
				tree[now].ne[x >> i & 1] = ++idx;
			now = tree[now].ne[x >> i & 1];
		}
		++tree[now].cnt;
	}
	inline pair<int, int> qry(int x)
	{
		int now = 1, val = 0, anot = 0;
		for (int i = 29; ~i; --i)
		{
			if (tree[now].ne[x >> i & 1])
				now = tree[now].ne[x >> i & 1], anot |= (x >> i & 1) * (1 << i);
			else
				now = tree[now].ne[~x >> i & 1], val |= (1 << i), anot |= (~x >> i & 1) * (1 << i);
		}
		return {anot, val};
	}
    inline int solve(vector<int> &a, int dep)
    {
    	if (a.empty())
    		return 0;
    	if (a.size() == 2)
    		return a[0] ^ a[1];
    	if (dep < 0)
    		return 0;
    	vector<int> v1, v2;
    	for (int &i : a)
    		((i >> dep & 1) ? v1 : v2).emplace_back(i & (INT_MAX ^ (1 << dep)));
    	assert(v1.size() % 2 == v2.size() % 2);
    	if (~v1.size() & 1)
    		return max(solve(v1, dep - 1), solve(v2, dep - 1));
    	else
    	{
    		for (int &i : v1)
    			ins(i);//, cerr << "ins: " << i << '\n';
    		int anot = -1, val = 1e18, now = -1;
    		for (int &i : v2)
    		{
    			pair<int, int> tmp = qry(i);
    			int x = tmp.first, y = tmp.second;
    			if (y < val)
    				val = y, anot = i, now = x;
			}
			v1.clear(), v2.clear();
			for (int &i : a)
				if (i >> dep & 1)
				{
					if ((i & (INT_MAX ^ (1 << dep))) == now)
						now = -1;
					else
						v1.emplace_back(i & (INT_MAX ^ (1 << dep)));
				}
				else
				{
					if ((i & (INT_MAX ^ (1 << dep))) == anot)
						anot = -1;
					else
						v2.emplace_back(i & (INT_MAX ^ (1 << dep)));
				}
			for (int i = 0; i <= idx + 1; ++i)
				tree[i].ne[0] = tree[i].ne[1] = tree[i].cnt = 0;
			idx = 1;
    		return max({solve(v1, dep - 1), solve(v2, dep - 1), val + (1 << dep)});
		}
	}
    inline void main([[maybe_unused]] int _ca, [[maybe_unused]] int _atc)
    {
        int n;
        cin >> n;
        vector<int> a;
        for (int i = 1; i <= n + n; ++i)
        {
        	int x;
        	cin >> x;
        	a.emplace_back(x);
		}
        cout << solve(a, 29) << '\n';
    }
} // namespace Loyalty
```

---

### 题解 9：【玫瑰】【玫瑰】【玫瑰】

- 作者：WeWantToRun（UID 224129）
- 发布时间：2024-08-25 18:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v0xmluiq

不难证明答案等于两两分组之后每一组异或和 max 的最小值，因为 bob 一定可以选和 alice 同组的。

按位考虑，如果最高位有偶数个 $1$，那这一位就没东西，递归下去做。否则字典树维护一下两个集合各出一个数异或最小值即可。时间复杂度 $O(n\log V)$，因为每个数只会进出一次字典树。

[submission](https://atcoder.jp/contests/arc122/submissions/57123500)

---

### 题解 10：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3i09oc8q

妙不可言。

就相当于，每次 A 选出来了一个元素，要求 B 给它配对，只要 B 有一个想要的全局的配对方案，最后一定可以达成。

所以问题变成了把 $2n$ 个元素两两分组，然后使得它们的异或和的最大值最小。

从高到低逐个考虑每一位？

显然，对于最高位 $i$，如果有奇数个元素 $\ge 2^i$，最后这一位肯定是有了。

如果第 $i$ 位可以为 $0$，就把所有的元素分成了两拨，只能内部匹配，变成两个子问题。

如果不可以，此时直接考虑下一位。

不管怎么样，分治都是 $O(n\log n)$。

---

上面的做法有点问题：

就是如果不可以，此时我们应该就要得到答案。此时最大值就会在这两拨数中产生。

我们像要求两拨数各选一个的最大值，对其中一拨建字典树即可，然后结束分治。

复杂度还是 $O(n\log n)$ 的，因为每个数只会被插入字典树一次或查询一次。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define ll long long 
#define int long long 
#define LG(x) (31^__builtin_clz(x))
#define x first
#define y second
#define pii pair<int,int>
const int N=400050,mod=1e9+7;
namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void read(char *s){
        char ch=gc();
        while(ch<33||ch>126)ch=gc();
        while(ch>=33&&ch<=126) (*s++)=ch,ch=gc();
        *s=0;
    }
    inline int ksm(int a,int b=mod-2){
        int res=1;
        while (b){
            if (b&1) res=1ull*res*a%mod;
            a=1ull*a*a%mod,b>>=1;
        }
        return res;
    }
    int fac[N],ifac[N],inv[N],now=-1;
    inline void init(int n){
        if (now>=n) return ;
        fac[0]=fac[1]=ifac[0]=ifac[1]=inv[0]=inv[1]=1;
        for (int i=max(2ll,now);i<=n;i++) {
            inv[i]=1ull*(mod-mod/i)*inv[mod%i]%mod;
            fac[i]=1ull*fac[i-1]*i%mod;
            ifac[i]=1ull*ifac[i-1]*inv[i]%mod;
        }
        now=n;
    }
    inline int C(int n,int m) {
        if (n<m||m<0) return 0;
        return 1ull*fac[n]*ifac[m]%mod*ifac[n-m]%mod;
    }
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;

int n,a[N],b[N];
int tr[N*30][2],tot;
inline void ins(int x){
    int p=0;
    for (int i=29;i>=0;i--){
        int c=(x>>i)&1;
        if (!tr[p][c]) tr[p][c]=++tot,tr[tot][0]=tr[tot][1]=0;
        p=tr[p][c];
    }
}
inline int query(int x){
    int p=0,ans=0;
    for (int i=29;i>=0;i--){
        int c=(x>>i)&1;
        if (tr[p][c]) p=tr[p][c];
        else ans|=1<<i,p=tr[p][c^1];
    }
    return ans;
}

inline int solve(int l,int r,int k,int res){
    if (k==-1) return res;
    int pl=l,pr=r;
    for (int i=l;i<=r;i++) 
        if ((a[i]>>k)&1) b[pl++]=a[i];else b[pr--]=a[i];
    for (int i=l;i<=r;i++) a[i]=b[i];
    if ((pl-l)&1){
        tot=0;tr[0][0]=tr[0][1]=0;
        int res=2e9;
        for (int i=l;i<pl;i++) ins(a[i]);
        for (int i=pl;i<=r;i++) res=min(res,query(a[i]));
        return res;
    }
    else {
        int res=0;
        if (l<=pl-1) res=max(res,solve(l,pl-1,k-1,res));
        if (pl<=r) res=max(res,solve(pl,r,k-1,res));
        return res;
    }
}

signed main(){
    n=read();
    for (int i=1;i<=n*2;i++) a[i]=read();
    printf("%lld\n",solve(1,n*2,29,0));
    return 0;
}

```
:::

---

### 题解 11：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-09-09 18:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oe266f3w

由于鲍勃是后手，那么可以对于所有数两两分组，艾丽丝删一组中的一个鲍勃就删另一个，鲍勃就可以控制答案，那么最后的游戏得分一定最小。那么现在就求怎么两两分组使得亦或后答案最小。我们考虑 trie 树上分治，从高位到低位建 01trie。假设分治到的节点为 $i$ 于第 $d$ 层，那么其儿子第 $d$ 位往上都应是相同的，那么其左右儿子就应为第 $d$ 位为 $1$ 的和为 $0$ 的。若两者中元素皆为偶数，那么显然第 $d$ 位不会有贡献，因为可以在各自子树中两两配对，分治到左右儿子即可。对于两个为奇的，就没有必要递归左右儿子，因必然会出现左子树匹配右子树的情况，此时第 $d$ 为有贡献所以亦或出来的答案肯定会比儿子的大。那么此时我们就贪心的选两个子树中亦或和最小的两个数做匹配即可，这个也能用同一颗 trie 做。做完了。

[code](https://atcoder.jp/contests/arc122/submissions/78930988)

---

### 题解 12：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：anke2017（UID 1076971）
- 发布时间：2026-03-25 22:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rd461knt

下文用 xor 或者 $\oplus$ 代表异或。

这个博弈看起来就很吓人。但由于 $x\oplus y=y\oplus x$，所以 Alice 不管以什么顺序选，Bob 都可以让所有 $n$ 个数变成他想要的值。

所以我们就是给定了 $2N$ 个数，然后想要两两配对，使配成的 $N$ 对的 xor 值最大的一对最小化。

考虑到这个，我们可以按位贪心，并发现按位贪心的话，这个问题放到 01-trie 上会比较好做。

假设当前的 01-trie 节点为 $x$，并且要求对这个节点下所有的数跑原问题，答案是多少，并记为 $f(x)$。

- 如果这个节点下没有任何数，答案显然为 $0$。
- 否则，令它的左儿子是 $p$，右儿子是 $q$，如果答案的这一位为 $0$，那肯定不能有左儿子的点和右儿子的点进行 xor（否则根据 01-trie 的插入，这意味着答案这一位一定为 $1$，因为这一 xor 得到的数这一位一定为 $1$），这显然等价于 $p$ 管的值数量为偶数。于是直接返回 $\max(f(p),f(q))$。
- 否则，答案这一位都是 $1$ 了，我们可以直接摆烂，只考虑这一对值的 xor 最小是多少，然后其他元素随便与这一位相同的元素配对，就不会让答案更大。枚举这一对 xor 的数中左边的是什么，然后转为求 xor 最小，这直接在 01-trie 上查询即可。

空间复杂度易知为 $O(n\log V)$。由于每个数最多造成 $1$ 次 0-1 trie 查询，所以时间复杂度也为 $O(n\log V)$。

---

### 题解 13：题解：AT_arc122_d [ARC122D] XOR Game

- 作者：zengzidi（UID 1363092）
- 发布时间：2025-10-28 16:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/airdl46h

我们可以发现，Bob 可以先将数分为 $n$ 对，然后 
Alice 选一个，Bob 选其对应的数。所以题面相当于分出 $n$ 对数，使每一对的异或结果中最大值最小。

我们可以建立一棵 01-trie，可以发现，为了让结果的最大值最小，我们应该让结果更高位尽可能地为 $0$，所以我们应该尽可能的让更高位的 $1$ 和 $1$ 一对，$0$ 和 $0$ 一对。

我们从 01-trie 的根出发 dfs，设 $c[x][0]$ 是 $x$ 的 $0$ 子树的根，$c[x][1]$ 是 $x$ 的 $1$ 子树的根。$b[x]$ 为以 $x$ 为根的子树中包含多少个数。$w$ 是当前 dfs 处理的位。则 dfs 到 $x$ 点时，有以下几种情况。

1. $w=-1$，返回 $0$。

2. $b[c[x][0]]$、$b[c[x][1]]$ 都是偶数，则让两子树内部两两配对，当前位为 $0$，继续向两子树 dfs 搜索，向 $(c[x][0],w-1)$、$(c[x][1],w-1))$ 继续 dfs，返回两者的更小值。

3. $b[c[x][0]]$、$b[c[x][1]]$ 都是奇数，则从两子树中分别选取一个，返回从两子树中各选一个异或的最小结果。

由于 dfs 过程中，当前子树所包含的数的数量必为偶数，所以不会出现 $0$ 子树和 $1$ 子树包含的数的数量一奇一偶的情况。

我们现在思考从两子树中分别选取一个，怎么才能让异或结果最小。由于我们应该让最高位尽可能为 $0$，所以我们就尽可能的让两边同时选择 $0$ 或 $1$。如果都有 $1$ 子树，就都向 $1$ 走，如果都有 $0$ 子树，就都向 $0$ 走，返回都向 $1$ 或 $0$ 走的最小值。否则，就一个向 $0$、一个向 $1$ 的最小值。

代码如下。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=1e5+5;
int c[maxn*32][2],n,m,a[maxn],b[maxn*31];
int add(int x)//0-1 trie 的加点操作 
{
	int u=1;
	for(int i=29;i>=0;i--)
	{
		int t=(x>>i)&1;
		if(c[u][t]==0)c[u][t]=++m;
		u=c[u][t];
		b[u]++;
	}
}
int query(int x,int y,int w)//从x子树和y子树中选一个，处理到了w位 
{
	if(w==-1)return 0;
	int z=1e17;
	if(c[x][0]!=0 && c[y][0]!=0)z=min(z,query(c[x][0],c[y][0],w-1));
	if(c[x][1]!=0 && c[y][1]!=0)z=min(z,query(c[x][1],c[y][1],w-1));
	if(z<1e17)return z;
	if(c[x][1]!=0 && c[y][0]!=0)z=min(z,(1<<w)^query(c[x][1],c[y][0],w-1));
	if(c[x][0]!=0 && c[y][1]!=0)z=min(z,(1<<w)^query(c[x][0],c[y][1],w-1));
	return z;
}
int dfs(int x,int w)
{
	if(x==0)return 0;
	if(b[c[x][0]]&1)
	{
		return query(c[x][0],c[x][1],w-1)^(1<<w);
	}
	return max(dfs(c[x][0],w-1),dfs(c[x][1],w-1));
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	m=1;
	cin>>n;
	for(int i=1;i<=n*2;i++)
	{
		int x;
		cin>>x;
		add(x);
	}
	cout<<dfs(1,29)<<'\n';
    return 0;
}
```

---

### 题解 14：[ARC122D] XOR Game

- 作者：pikiuk（UID 340803）
- 发布时间：2023-10-13 15:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7782eyoj

由于 Alice 的选择是极其被动的，而且 $x\oplus y=y\oplus x$，因此原问题和博弈没啥关系，本质上就是两两配对，使得两两按位异或的最大值最小。

注意到最终的分数是所有记录在笔记本上的分数的最大值，因此这个问题是满足按位贪心的，因此我们逐位考虑。

若当前考虑到了第 $k$ 位，则可以分两种情况考虑：

- 这一位上的异或和为 $0$，那么一定可以找到某一种配对方案，使得 $x\oplus y$ 在这一位上总是 $0$。具体的，要按 $0-0$ 和 $1-1$ 配对，因此原本的数被划分为两个集合，且只能集合内部配对，这相当于一个子问题。
- 否则，这一位上必然会有一个 $1$，且容易构造一种办法使得只有一对数的异或在这一位上是 $1$，而剩下的数字再递归下去是没有意义的，而找到这一对数可以用 trie 维护。

---

