# AT_agc047_b [AGC047B] First Second

- 难度：提高+/省选−（difficulty=4）
- 标签：字典树 Trie
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc047_b

## 题目描述

Limak 可以反复执行以下操作：从字符串的前两个字符中去掉其中一个。例如，$abcxyx \rightarrow acxyx \rightarrow cxyx \rightarrow cyx$。

给定 $N$ 个互不相同的字符串 $S_1, S_2, \ldots, S_N$。在所有 $N \cdot (N-1) / 2$ 个无序对 $(S_i, S_j)$ 中，有多少对满足リマク可以通过上述操作从一个字符串得到另一个字符串？

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出满足 Limak 可以从一个字符串得到另一个字符串的无序对 $(S_i, S_j)$（$i \neq j$）的个数。

## 样例

### 样例输入 #1

```text
3
abcxyx
cyx
abc
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
6
b
a
abc
c
d
ab
```

### 样例输出 #2

```text
5
```

## 提示

## 限制条件

- $2 \leq N \leq 200\,000$
- $S_i$ 由小写英文字母 `a` - `z` 组成。
- $S_i \neq S_j$
- $1 \leq |S_i|$
- $|S_1| + |S_2| + \ldots + |S_N| \leq 10^6$

## 样例解释 1

满足条件的对只有 $(abcxyx, cyx)$。

## 样例解释 2

满足条件的对有 $(b, abc)$、$(a, abc)$、$(abc, c)$、$(b, ab)$、$(a, ab)$，共 $5$ 对。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_agc047_b [AGC047B] First Second（哈希）

- 作者：Little_Zyl（UID 804172）
- 发布时间：2025-11-18 20:01
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/j2cdtiuo

~~使用哈希可以水过大部分字符串题~~
## 思路
假设现有两个字符串 $S1$ 与 $S2$，其中 $S1$ 的长度更短。那么，若这两个字符串要满足要求，则 $S1$ 除第一个字符外的其他字符做组成的串需要是 $S2$ 的后缀，且 $S1$ 的第一个字符要在 $S2$ 除开之前那个后缀的其余部分出现。

换个说法：若 $S1$ 由字符 $c1$ 与字符串 $s1$ 组成，$S2$ 由字符串 $s2$ 与字符串 $s3$ 组成，若这两个字符串要满足要求，则需要满足 $s1$ 与 $s3$ 相等，且 $c1$ 要在 $s2$ 中出现。

于是我们就可以来完成这道题了。先将所有串按长度大小从小到大排个序。对于每个串，枚举它的所有后缀，对于每个后缀，我们用一个`map`存储其能与哪些字符拼成先前出现了的长度更短的字符串，然后再用一个标记看这些字符是否在这个字符串除开当前后缀的地方出现过就行了。统计完答案后，再将该字符串加入`map`就行了。

其中，取后缀需要用哈希优化一下，因为直接`substr`的复杂度是 $O(n)$ 的，会超时。另外，再记得特判一下长度为 $1$ 的情况。具体细节请参考代码。

## 完整代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ull unsigned long long
const int N=2e5+5,M=1e6+5;
int n,m,bjt[123],ans;
string s[N];
map<ull,string>mp;
ull p[M],P[M];
ull hp(int l,int r){return p[r]-p[l-1]*P[r-l+1];}
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	P[0]=1,P[1]=131;
	for(int i=2;i<M;i++)P[i]=P[i-1]*P[1];
	for(int i=1;i<=n;i++)cin>>s[i];
	sort(s+1,s+n+1,[](string i,string j){return i.size()<j.size();});
	for(int i=1;i<=n;i++){
		m=s[i].size(),p[0]=s[i][0];
		for(int j=1;j<m;j++)
			p[j]=p[j-1]*P[1]+s[i][j];
		memset(bjt,0,sizeof bjt);
		for(int j=0;j<m;j++){
			if(j>0){
				string tmp=mp[hp(j,m-1)];
				for(int k=0;k<tmp.size();k++)
					ans+=bjt[tmp[k]];
			}
			bjt[s[i][j]]=1;
		}
		string tmp=mp[0];
		for(int k=0;k<tmp.size();k++)ans+=bjt[tmp[k]];
		mp[(m>1?hp(1,m-1):0)]+=s[i][0];
	}
	cout<<ans;
	return 0;
}
```
[AC记录](https://atcoder.jp/contests/agc047/submissions?f.Task=&f.LanguageName=&f.Status=&f.User=Little_Zyl)

---

### 题解 2：题解：AT_agc047_b [AGC047B] First Second

- 作者：dangerous_tDp（UID 800482）
- 发布时间：2025-06-11 21:20
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/is13imot

### 分析
不妨先看一下题目，然后把目光放在这一句话上面：当 $|s_i| \ge 2$ 时，删去 $s_i$ 的前两个字符中的任意一个字符。  
于是我们揣摩（cai）一下这句话的意义： 

首先，既然每 2 个字符中就要删去一个字符，那么剩下的字符串中的后面若干个连续的字符必然是原字符串的后缀（蒟蒻下面将其称为强符合后缀）。

其次，如果上一步删去了两个字符中靠后的那个，那么当前一步就只能选择只保存最前面的字符或把最前面的字符删去，让当前第二个字符成为最前面保存的字符，即最终剩下的字符串最前面的一个字符与这个字符串的强符合后缀在不包含的情况下必然在当前字符串中相邻！  

也就是说，我们需要一种算法，可以判断两个字符串的相等后缀并存储长度，并在 $O(\sum_{i = 1} ^ n |s_i|)$ 的时间复杂度内求得每个字符串对应后缀上的符合上述条件的字符串数量......  
那么，我们就可以利用字典树（其实是看到了算法标签）！
### 实现
- 构造字典树：

用结构体存储当前子树的子节点和以当前节点结尾的字符串数量（当然，为判断后缀需要将字符串倒置后存储）。
```cpp
struct node{
	int num, vis[30]; //如上
}t[1000010];
```
- 建树：

这部分不必多说，只需注意处理以当前字符结尾的字符串数量，具体看代码。
```cpp
int now = 0;
for (int j = s[i].size() - 1; j >= 0; j --){//注意倒序遍历
    if (!t[now].vis[s[i][j] - 'a'])t[now].vis[s[i][j] - 'a'] = ++ len;//若没有对应的子节点，则建一个子树
    now = t[now].vis[s[i][j] - 'a'];//更新子树下标以遍历存储整个字符串
}
t[now].num ++;//将以当前字符为结尾的字符串数加1
```
- 对每一个字符串进行遍历并求得其每个后缀符合的字符串数量：

我们可以用一个 $cnt$ 数组表示遍历字符串的过程中当前还没被遍历到的子串中每个字符出现的次数，每次判断剩下的字符是否在其他字符串中出现过......鄙人不善言辞，请看代码：
```cpp
int now = 0;
memset(cnt, 0, sizeof(cnt));
for (int j = 0; j < s[i].size(); j ++)cnt[s[i][j] - 'a'] ++;//处理cnt数组
for (int j = s[i].size() - 1; j > 0; j --){//j > 0是为了防止把当前字符串判进去
    for (int k = 0; k < 26; k ++){
      if (cnt[k])ans += t[t[now].vis[k]].num;//如果在后面出现过就加上以当前位置为结尾的字符串数量
    }
    now = t[now].vis[s[i][j] - 'a'], cnt[s[i][j] - 'a'] --;//更新子树编号并减去当前遍历的字符
}
```
**然后，重点来了：**

奉上完整代码！
```cpp
#include <bits/stdc++.h>
using namespace std;
struct node{
	int num, vis[30]; 
}t[1000010];
int n, len, cnt[30], ans;
string s[200010];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n;
	for (int i = 1; i <= n && cin >> s[i]; i ++){
		int now = 0;//建树
		for (int j = s[i].size() - 1; j >= 0; j --){
			if (!t[now].vis[s[i][j] - 'a'])t[now].vis[s[i][j] - 'a'] = ++ len;
			now = t[now].vis[s[i][j] - 'a'];
		}
		t[now].num ++;
	}
	for (int i = 1; i <= n; i ++){
		int now = 0;//查询
		memset(cnt, 0, sizeof(cnt));
		for (int j = 0; j < s[i].size(); j ++)cnt[s[i][j] - 'a'] ++;
		for (int j = s[i].size() - 1; j > 0; j --){
			for (int k = 0; k < 26; k ++){
				if (cnt[k])ans += t[t[now].vis[k]].num;
			}
			now = t[now].vis[s[i][j] - 'a'], cnt[s[i][j] - 'a'] --;
		}
	}
	cout << ans;//潇洒输出
	return 0;
}
```
完！

---

### 题解 3：题解：AT_agc047_b [AGC047B] First Second

- 作者：Objective（UID 734491）
- 发布时间：2025-11-25 14:52
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/j67vk418

[![点我前往博客园食用](https://img.shields.io/badge/CNBlogs-Solution-blue?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU+Q29kZW1lbnRvcjwvdGl0bGU+PHBhdGggZD0iTTguNDg3IDE0Ljg4N2MuMzkgMCAuNzA2LjMxNC43MDYuN2EuNzAzLjcwMyAwIDAgMS0uNzA2LjdINS42MzJhLjcwMy43MDMgMCAwIDEtLjcwNy0uN2MwLS4zODYuMzE3LS43LjcwNy0uN3ptLjY5LTIuNTkzYy4zOSAwIC43MDYuMzE1LjcwNi43YS43MDMuNzAzIDAgMCAxLS43MDcuN0g1LjY0OGEuNzAzLjcwMyAwIDAgMS0uNzA2LS43YzAtLjM4Ni4zMTYtLjcuNzA2LS43em0zLjg2NC0zLjQ2YTIuMTA5IDIuMTA5IDAgMCAxIDIuMTE4LTIuMDk5IDIuMTA5IDIuMTA5IDAgMCAxIDIuMTE4IDIuMSAyLjExNSAyLjExNSAwIDAgMS0yLjExOCAyLjEwMyAyLjExNiAyLjExNiAwIDAgMS0yLjExOC0yLjEwNFptNi4yNTkgNi41NTljLjEuNjE5LS4zNzggMS4xOC0xLjAwNSAxLjE3OGgtNi4yNzJhMS4wMTYgMS4wMTYgMCAwIDEtMS4wMDUtMS4xNzhjLjMxNS0xLjk0MiAxLjM5MS0zLjUwOSAyLjc5Ni00LjEzYTIuNzY4IDIuNzY4IDAgMCAwIDIuNjkgMGMxLjQwNS42MjEgMi40ODIgMi4xOSAyLjc5NiA0LjEzem0tOC43MTItNC4yOWMtOC4zOCAwLS4xNDctLjAwMi00Ljk0MS0uMDAyYS43MDMuNzAzIDAgMCAxLS43MDctLjdjMC0uMzg2LjMxNy0uNy43MDctLjdsNC45NDEuMDAxYy4zOSAwIC43MDcuMzE0LjcwNi43MDFhLjcwMi43MDIgMCAwIDEtLjcwNi43em0tNC45NC0yLjU5NGEuNzAyLjcwMiAwIDAgMS0uNzA3LS43YzAtLjM4Ni4zMTctLjcuNzA3LS43aDQuOTRjLjM4OSAwIC43MDUuMzEzLjcwNS43YS43MDMuNzAzIDAgMCAxLS43MDYuNjk5em03LjgwOSAxMC4xMTdhLjY1OC42NTggMCAwIDAgLjY2LS42NTRoNy4wNnYtMTIuNkgyLjgyNHYxMi41OTloNy4wNTljMCAuMzYxLjI5NS42NTQuNjYuNjU0ek0yNCAxNy45NzJ2Ljk1N2MwIC42MDUtLjQ5NiAxLjA5Ni0xLjEwNiAxLjA5NkgxLjEwNmMtLjYxIDAtMS4xMDYtLjQ5LTEuMTA2LTEuMDk2di0uOTU3aDEuNDEzVjUuMzU3YzAtLjc2My42MjMtMS4zODIgMS4zOTQtMS4zODJoMTguMzg3Yy43NyAwIDEuMzk0LjYxOSAxLjM5NCAxLjM4MnYxMi42MTVaIi8+PC9zdmc+)](https://www.cnblogs.com/federico-prask/articles/19269968)

$\text{upd on 2025/11/2}$：顺序编排更适人，把一些说法改的更合理一些。

## 思路与算法

首先我们注意到，它的删除操作就是在前面任意长度中只保留 $1$ 个字符，并保留后面剩下的整个串。

这个时候，由于~~刚刚~~之前学过 Trie，我第一时间想到了可以用后缀的 Trie 来维护后缀，来看哪些字符串有着相同的字符后缀。

我们来看看算法的具体实现。

根据样例，我们首先将字符串反向处理，可以建出这样的 Trie：

![1](https://cdn.luogu.com.cn/upload/image_hosting/196rocws.png)


:::info[不会字符串反向建 Trie 的看过来]
```cpp
void AddStrRev(std::string s) {
	int pos = 0;
	// 实际上就只要改这里（循环条件）
	for (int i = s.size() - 1; i >= 0; i--) {
		if (!nodes[pos].son[s[i] - 'a']) {
			nodes[pos].son[s[i] - 'a'] = ++num;
		}
		pos = nodes[pos].son[s[i] - 'a'];
	}
	nodes[pos].CntEnd++;
}
```
:::


（记得在每个节点记录以该节点结尾的字符串数量）

~~（为什么图床的 logo 这么大啊）~~

然后，我们注意到，`abcxyx` 与 `cyx` 拥有相同的后缀（Trie 上的前缀），且 `cyx` 除去与 `abcxyx` 相同的后缀 `yx` 后只剩了 $1$ 个字母 `c`。

> 注：我们这里令 $|S|$ 表示字符串 $S$ 的长度。

我们令原字符串为 $S$ 变成的字符串为 $T$，我们注意到当 $|T| > 1$ 时，有 $T[2:|T|] = S[|S| - |T| + 2:|S|]$ 且 $T[1] \in S[1, |S| - |T| + 1]$。

上面这句话没有看懂没关系，我来~~翻译~~用人话简单的讲一下：

> 我们令原字符串为 $S$ 变成的字符串为 $T$，我们注意到当 $|T| > 1$ 时，字符串 $T$ 从第二个字符到 $T$ 的最后一个字符的字串应该与 $S$ 的倒数第 $(|T| - 1)$ 个字符（即正数第 $(|S| - |T| + 2)$ 个字符）到 $S$ 的最后一个字符的字串应该相同，且 $T$ 的第一个字符应该与 $S$ 的第一个字符到到数第 $(|T| - 2)$ 个字符（即正数第 $(|S| - |T| + 1)$ 个字符）之间的任意一个字符相同。
> 
> （这么看好像数学写法特别简单明了）

明白了性质，我们就统计每个字符串能够变成的字符串个数。

首先，我们不管有多少个字符将要成为公共后缀，我们先统计所有的字符个数（因为有且仅有一个字符的字符串且该字符在当前查询的字符串中出现了也是可行的）。

![2](https://cdn.luogu.com.cn/upload/image_hosting/0mj853r1.png)

（涂绿的部分表示这个节点标记了单词的结束，边上的 $CntEnd$ 就是涂绿的节点的 $CntEnd$ 值，即以该节点结尾的字符串数量的标记）

:::success[为什么使用 `int` 而不是用 `bool`]
因为题目没说字符串会不一样。
:::

首先我们在根节点进行搜索，我们发现它的子结点没有一个是有结束标记的，因此我们跳过，到下一层，并下一层字母所对应的 $cnt[]$ 减一（即 $cnt[23]$）。

![3](https://cdn.luogu.com.cn/upload/image_hosting/fnylozys.png)

显然，在这次操作中同样没有子结点带有标记，我们继续向下。

![4](https://cdn.luogu.com.cn/upload/image_hosting/255flrtd.png)

这次我们惊奇的发现，它有一个子结点具有结束标记而且在我们的 $cnt$ 数组中该节点的字符所对应的是有值的（即在我们当前判断的字符串当中剩余的用作前缀的部分），这时我们统计上它的子结点（$son[2]$）的 $CntEnd$ 值。
接下来的操作就比较同理了。

接着，我们继续向下统计。（懒得说了，自己看图）
![5](https://cdn.luogu.com.cn/upload/image_hosting/ygafdkc2.png)
![6](https://cdn.luogu.com.cn/upload/image_hosting/azfmcm77.png)

:::warning[这对吗？？？]{open}
![7](https://cdn.luogu.com.cn/upload/image_hosting/7site8za.png)
:::

停停停！我们并不会到达 `B`。反过来想，如果我们到达了 `B`，那么 `A` 的 $CntEnd$ 就会被记入 $ans$ 中。因此，我们这里有一个简单的条件修改让它不到达 `B` 节点：$i > 0$（修改循环条件）。可能不是很能理解，不过这一个操作我们反过来想，如果 $i > 0$，那么意味着循环就只有 $(|S| - 1)$ 次，也就是只会搜 $(|S| - 1)$ 层。对于字符串 `abcxyx`，$|S| = 6$，只会搜 $5$ 层，由于 Trie 的根节点也搜过了，因此这个字符串的最后两个字符（节点）并不会被我们搜到。

文字可能讲不清，但是可以看代码，很好理解（自认为）。

:::info[本部分代码]
```cpp
int query(std::string s) {
	// 计数
	int cnt[30];
	// 字符串 s 所能变成的其他字符串数
	int ans = 0;
	// 用于遍历 Trie
	int pos = 0;
	// 局部变量先清空
	memset(cnt, 0, sizeof(cnt));
	// 统计——在后续的统计中，我们需要知道哪些字符在 s 的前缀部分仍然可用
	for (int i = 0; i < s.size(); i++) {
		cnt[s[i] - 'a']++;
	}
	// 反着建的 Trie，所以也要反着遍历
	for (int i = s.size() - 1; i > 0; i--) {
		for (int k = 0; k < 26; k++) {
			// 如果有且仅有一个节点，且在公共后缀上的子结点有结束标记
			if (cnt[k] && nodes[pos].son[k]) {
				// 统计
				ans += nodes[nodes[pos].son[k]].CntEnd;
			}
		}
		// 如果没有节点了（理论上不会，但我 RE 了，就加了一句）
		if (!nodes[pos].son[s[i] - 'a']) {
			break;
		}
		pos = nodes[pos].son[s[i] - 'a'];
		// 成为了后缀的一部分，不可用
		cnt[s[i] - 'a']--;
	}
	return ans;
}
```
:::

## 代码

```cpp
/*
 * @file first.cpp
 * @author Federico Prask
 * @date 2025-11-25
*/

#include <bits/stdc++.h>
#define file(s) \
	std::freopen(#s".in", "r", stdin), std::freopen(#s".out", "w", stdout)

using i64 = long long;
using ull = unsigned long long;
using i28 = __int128;
using f32 = double;
using ldb = long double;

inline int read() {
	register int x = 0, sign = 1;
	register char ch = getchar_unlocked();
	for (; !isdigit(ch); ch = getchar_unlocked()) {
		if (ch == '-') {
			sign = -1;
		}
		if (ch == EOF) {
			return EOF;
		}
	}
	for (; isdigit(ch); ch = getchar_unlocked()) {
		x = x * 10 + ch - '0';
	}
	return x * sign;
}

inline char readc() {
	register char ch = getchar_unlocked();
	for (; ch == ' ' || ch == '\n'; ch = getchar_unlocked()) {
		continue;
	}
	return ch;
}

inline std::string readstr() {
	register std::string s;
	register char ch = getchar_unlocked();
	for (; ch == ' ' || ch == '\n'; ch = getchar_unlocked()) {
		continue;
	}
	for (; isalnum(ch); ch = getchar_unlocked()) {
		s += ch;
	}
	return s;
}

constexpr int LEN = 1e6 + 5;

// 谁家好人天天做封装啊
namespace DataStruct {
	template<const int N>
	class Trie {
		private:
			int num = 0; 
			struct Node{
				int CntEnd, son[30];
				char c;
			}nodes[N];
		public:
			void AddStrRev(std::string s) {
				int pos = 0;
				for (int i = s.size() - 1; i >= 0; i--) {
					if (!nodes[pos].son[s[i] - 'a']) {
						nodes[pos].son[s[i] - 'a'] = ++num;
					}
					pos = nodes[pos].son[s[i] - 'a'];
				}
				nodes[pos].CntEnd++;
			}
			int query(std::string s) {
				int cnt[30];
				int ans = 0;
				int pos = 0;
				memset(cnt, 0, sizeof(cnt));
				for (int i = 0; i < s.size(); i++) {
					cnt[s[i] - 'a']++;
				}
				for (int i = s.size() - 1; i > 0; i--) {
					for (int k = 0; k < 26; k++) {
						if (cnt[k] && nodes[pos].son[k]) {
							ans += nodes[nodes[pos].son[k]].CntEnd;
						}
					}
					if (!nodes[pos].son[s[i] - 'a']) {
						break;
					}
					pos = nodes[pos].son[s[i] - 'a'];
					cnt[s[i] - 'a']--;
				}
				return ans;
			}
	};
}

void work() {
	int n = read();
	std::string s[200005];
	DataStruct::Trie <LEN> t;
	for (int i = 1; i <= n; i++) {
		s[i] = readstr();
		t.AddStrRev(s[i]);
	}
	int ans = 0;
	for (int i = 1; i <= n; i++) {
		std::string tmp = s[i];
		ans += t.query(tmp);
		
	}
	printf("%d\n", ans);
	return ;
}

int main() {
	#ifndef ONLINE_JUDGE
	file(first);
	#endif

	#ifdef CPPIO
	std::cin.tie(0) -> sync_with_stdio(0);
	#endif

	work();

	return 0;
}
```

点个赞再走呗 qwq。

---

### 题解 4：[AGC047B] First Second 题解

- 作者：zymooll（UID 289296）
- 发布时间：2023-07-11 19:30
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8szfg6lz

### 题目大意

对于一组字符串 $\{S_i\}$，求所有 $\sum^{i \le n}_{i=1} S_i$ 删去任意次 $S_{i,1}$ 和 $S_{i,2}$ 后得到的串 $S' \in \{S_i\}$ 的匹配个数。

### 主要思路

可以发现，对于单个字符串删去任意次 $S_{i,1}$ 和 $S_{i,2}$ 后，该字符串会变为四部分，第一部分为被删去段，第二部分为单个字符，第三部分也为被删去段，第四部分为原字符串的后缀。

所以我们可以将 $\{S_i\}$ 按后缀建立字典树，注意在查询时要注意对于第二部分的处理，详细请参见代码。

### 参考代码

```cpp
// Author:zymooll

#include<bits/stdc++.h>
#define getchar getchar_unlocked
#define putchar putchar_unlocked
#define int long long
using namespace std;
int read(){
	int s=0,w=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-')w=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9'){
		s=s*10+c-'0';
		c=getchar();
	}
	return s*w;
}
void print(int x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>=10)print(x/10);
	putchar(x%10+'0');
	return;
}
const int NMax=2e5;
const int SMax=1e6;
int n;
struct Trie{
    struct Node{
        int tail,son[30];
    }t[SMax+10];
    int ncnt=1;
    void radd(string s){
        int u=1;
        for(int i=s.size()-1;i>=0;i--){
            if(!t[u].son[s[i]-'a'])t[u].son[s[i]-'a']=++ncnt;
            u=t[u].son[s[i]-'a'];
        }
        t[u].tail++;
        return;
    }
    int ask(string s){
        int tot[30];
        memset(tot,0,sizeof(tot));
        for(char i:s)tot[i-'a']++;
        int u=1,ans=0;
        for(int i=s.size()-1;i>0;i--){
            for(int j=0;j<26;j++){
                if(tot[j])ans+=t[t[u].son[j]].tail;
            }
            u=t[u].son[s[i]-'a'];
            tot[s[i]-'a']--;
        }
        return ans;
    }
}T;
vector<string>q;
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	n=read();
    for(int i=1;i<=n;i++){
        q.push_back("");
        cin>>q[i-1];
        T.radd(q[i-1]);
    }
    int sum=0;
    for(int i=1;i<=n;i++){
        sum+=T.ask(q[i-1]);
    }
    print(sum);
	return 0;
}

```

### 后记

这题绿还是保守了点，蓝正正好好。

---

### 题解 5：AT_agc047_b [AGC047B] First Second 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-03-18 20:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lxc9tosr

好一个直接用自己以前写过的[弱智专栏](https://www.luogu.com.cn/article/ba4cocrb)水题解啊。。。

---

为了简化描述，之后将字符串的变化情况视作 $s \to t$。

题目有句话，说，当 $s$ 的长度 $\ge 2$ 的时候删除前两个字符中的一个。

我们来考虑一下这句话的意思。首先 $t$ 肯定有个后缀，和 $s$ 的后缀一模一样，哪怕长度为 $0$。

并且呢，如果上一步删去了 $s$ 的前两个字符中位置靠后的那个，那么现在这一步就只能选择，保存最前面的字符，或把最前面的字符删去了。即最终经过若干次变化后的 $s^{\prime}$ 的第一个字符，与 $s$ 的那个与 $t$ 重合的后缀，在不包含的情况下必然在 $s$ 中相邻！

那么上字典树就好了。

实现很简单，在 `Ask` 函数里多算点东西就好了。不过由于计算时需要 $f$ 数组来辅助，因此虽然此题没有 `Del` 函数但还是要计算 $f$ 数组哦。并且这个 $f$ 的定义与之前所提到的略有偏差，它不是走过的个个位置都记，而是在结尾处记录。

具体……看代码吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define pii pair<int,int>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 1e6+5;
int n,Cnt,tree[N][30];
LL f[N],Ans,p[30];string s[N];
void Add(string str){
    int now=0;
    for(int k=str.size()-1;k>=0;k--){
        int x=str[k]-'a';
        if(!tree[now][x])tree[now][x]=(++Cnt);
        now=tree[now][x];
    }
    f[now]++;return;
}
LL Ask(string str){
    memset(p,0,sizeof(p));
    for(int k=0;k<str.size();k++)p[str[k]-'a']++;
    int now=0;LL res=0;
    for(int k=str.size()-1;k>0;k--){
        int x=str[k]-'a';
        for(int i=0;i<26;i++)
            if(p[i])res+=f[tree[now][i]];
        now=tree[now][x],p[x]--;
    }
    return res;
}
int main(){
    ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);cin>>n;
    for(int i=1;i<=n;i++){cin>>s[i];Add(s[i]);}
    for(int i=1;i<=n;i++)Ans+=Ask(s[i]);
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 6：题解：AT_agc047_b [AGC047B] First Second

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2025-07-15 23:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g1vsej6d

模拟一下操作过程就会发现，如果长为 $len_i$ 的 $s_i$ 能通过操作变成长为 $len_j$ 的 $s_j$，那么它们必然满足拥有长为 $len_j-1$ 的相同后缀这一条件。

那么我们考虑将字符串倒着插入字典树，接着再对于每个字符串查一遍满足上述条件的字符串个数就做完了。实现和普通字典树差别不大。具体细节看代码。


```cpp
#include <bits/stdc++.h> 
using namespace std; 

int n, ans; 
const int N = 2e5 + 5; 
int cnt[30], idx; 
struct TRIE {
	int son[30]; 
	int ed; 
}trie[1000005]; //数组一定要开够！ 
string s[N];

void insert(string s){
	int len = s.size() - 1, id = 0; 
	for(int i = len; i >= 0; i--) { //倒着插入 
		int num = s[i] - 'a'; 
		if(!trie[id].son[num]) trie[id].son[num] = ++idx;  
		id = trie[id].son[num]; 
	}
	++trie[id].ed; //前缀（实际为后缀）数量增加 
	return; 
} 
int find(string s) {
	int len = s.size() - 1, id = 0, sum = 0; 
	memset(cnt, 0, sizeof(cnt)); 
	for(int c : s) ++cnt[c - 'a'];  
	for(int i = len; i > 0; i--) { //别把自己计进去了！ 
		int num = s[i] - 'a'; 
		for(int j = 0; j < 26; j++) {
			if(cnt[j]) {
				sum += trie[trie[id].son[j]].ed; 
			}
		}
		--cnt[num];
		id = trie[id].son[num]; 
	}
	return sum; 
} 

int main() {
	scanf("%d", &n); 
	for(int i = 1; i <= n; i++) {
		cin >> s[i]; 
		insert(s[i]); 
	} 
	for(int i = 1; i <= n; i++) {
		ans += find(s[i]); 
	}
	printf("%d", ans); 
	return 0;    
}
```

---

